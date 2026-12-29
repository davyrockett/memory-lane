"""Adds a song from one of David's music-notation lead sheets (Sibelius PDF, words under the notes) to data.json.

The words are read from the PDF (never retyped): syllables are joined where the sheet has a hyphen between them,
then cut into lines and sections by the word counts in `layout`. Each line starts with a capital.
The chart pages, rows and trim are made like in add-holiday-songs.py, with one mark per section.

   python3 tools/add-lead-sheet.py      -> adds the songs that aren't in data.json yet (never overwrites)
"""
import importlib.util, json, subprocess, time
from datetime import datetime, timezone
from pathlib import Path

import pypdf
from PIL import Image

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("holiday", HERE / "add-holiday-songs.py")
H = importlib.util.module_from_spec(spec); spec.loader.exec_module(H)

SHEETS = Path.home() / "Dropbox/Local/Sheet Music/Singer Songwriter/DRN PDFs for Setlist Helper"
SONGS = [dict(
    pdf=SHEETS / "ID Christmas Party 20201211/Have Yourself.pdf",
    id="song-have-yourself-a-merry-little-christmas",
    lyric_font="Plantin", chord_font="OpusChords",
    layout=[[6, 5, 10], [6, 4, 9], [7, 5, 7, 6], [8, 4, 8, 8]],   # words in each line, section by section
    rec=dict(
        title="Have Yourself a Merry Little Christmas", artist="Judy Garland", year=1944, cats=[H.GROUP], seconds=120,
        facts=["Judy Garland sang it in the 1944 movie Meet Me in St. Louis.",
               "The first version was so sad that Judy asked for happier words.",
               "Frank Sinatra asked for a cheerier line in 1957. That’s how the shining star got in the song."],
        listen=["Listen for the shining star.",
                "Listen for the faithful friends."],
        ask=["Which friends or family did you spend Christmas with?",
             "What did you put on top of your Christmas tree?",
             "Did you ever see Judy Garland in a movie?"])),
    dict(
    pdf=SHEETS.parent / "Songbooks/Wikifonia/Mel Torme, Robert Wells - The Christmas Song - Full Score.pdf",
    id="song-the-christmas-song",
    lyric_font="PlantinMTStd-Regular", chord_font="OpusChords",
    skip=["Voice"], extra=1,   # staff label; the second ending repeats the last word
    join=["be ing", "moth er's", "mistle toe", "Al though"],   # hyphens missing on the sheet
    fix={"Eskinos": "Eskimos", "ninety two": "ninety-two"},
    layout=[[6, 6, 7, 6], [7, 6, 7, 7], [7, 10, 7, 9], [7, 7, 8, 4]],
    rec=dict(
        title="The Christmas Song", artist="Nat King Cole", year=1946, cats=[H.GROUP], seconds=150,
        facts=["Mel Tormé and Bob Wells wrote it on a hot summer day in 1945, trying to think cool thoughts.",
               "Mel Tormé was only 19 years old at the time.",
               "Nat King Cole first recorded it in 1946, and sang it again several times over the years."],
        listen=["Listen for what’s roasting on the fire.",
                "Listen for the turkey and the mistletoe."],
        ask=["Have you ever eaten roasted chestnuts?",
             "What did your family cook for Christmas dinner?",
             "Did you ever get a kiss under the mistletoe?"])),
    dict(   # a picture, not text: public-domain words typed in, marks and trim placed by eye
    pdf=Path.home() / "Library/Containers/com.mgsdevelopment.forscore/Data/Documents/Auld Lang.pdf",
    id="song-auld-lang-syne",
    lyrics="""Should old acquaintance be forgot,
And never brought to mind?
Should old acquaintance be forgot,
And auld lang syne?

[Chorus]
For auld lang syne, my dear,
For auld lang syne,
We'll take a cup of kindness yet,
For auld lang syne.""",
    marks=[{"a": 0.18, "b": 0.503}, {"a": 0.565, "b": 0.903}], trim=[0.02, 0.025, 0.98, 0.985],
    rec=dict(
        title="Auld Lang Syne", artist="Traditional Scottish song", year=1788, cats=[H.GROUP], seconds=70,
        facts=["The Scottish poet Robert Burns wrote down the words in 1788.",
               "“Auld lang syne” is Scots for “old long since,” or “times gone by.”",
               "Guy Lombardo and his band played it on New Year’s Eve for almost 50 years."],
        listen=["Listen for the cup of kindness.",
                "Listen for how many times we sing “auld lang syne.”"],
        ask=["How did you celebrate New Year’s Eve?",
             "Is there an old friend you’d love to see again?",
             "Did you ever make a New Year’s resolution?"]))]


def words(path, lyric_font, chord_font, skip=(), join=()):
    """The sheet's words in order: {t, page, top, base} (top of the system's chords / words' baseline, 0–1)."""
    out = []
    for p, page in enumerate(pypdf.PdfReader(path).pages):
        ht = float(page.mediabox.height)
        frags, chords = [], []

        def v(t, cm, tm, fd, fs):
            font = str((fd or {}).get("/BaseFont", ""))
            x, y = tm[4] * cm[0] + cm[4], ht - (tm[5] * cm[3] + cm[5])
            if not t.strip() or t.strip() in skip:
                return
            for k, s in H.LIG.items():
                t = t.replace(k, s)
            if lyric_font in font:
                frags.append((y, x, t.strip()))
            elif chord_font in font:
                chords.append(y)
        page.extract_text(visitor_text=v)
        systems = []
        for y, x, t in sorted(frags):
            if systems and abs(systems[-1][0] - y) < 3:
                systems[-1][1].append((x, t))
            else:
                systems.append((y, [(x, t)]))
        for y, parts in systems:
            above = [c for c in chords if 20 < y - c < 60]
            if not above:
                continue   # title, composer, copyright line, page number
            glue = False
            for _, t in sorted(parts):
                if t == "-":
                    glue = True; continue
                if glue or (out and out[-1]["t"] + " " + t in join):
                    out[-1]["t"] += t
                else:
                    out.append({"t": t, "page": p, "top": (min(above) - 12) / ht, "base": (y + 4) / ht})
                glue = False
    return out


def read_sheet(s):
    """The song's sections (text) and marks, read from the sheet."""
    ws = words(s["pdf"], s["lyric_font"], s["chord_font"], s.get("skip", ()), s.get("join", ()))
    ws = ws[:len(ws) - s.get("extra", 0)]
    need = sum(map(sum, s["layout"]))
    if len(ws) != need:
        raise SystemExit(f"{s['id']}: the sheet has {len(ws)} words, the layout {need}: " + " ".join(w["t"] for w in ws))
    blocks, marks, i = [], [], 0
    for sec in s["layout"]:
        first, lines = ws[i + sec[0] // 2], []   # not the pickup words at the end of the line of music before
        for n in sec:
            line = " ".join(w["t"] for w in ws[i:i + n]); i += n
            lines.append(line[0].upper() + line[1:])
        last = ws[i - 1]
        text = "\n".join(lines)
        for a, b in s.get("fix", {}).items():
            text = text.replace(a, b)
        blocks.append(text)
        marks.append({"a": round(first["page"] + first["top"], 4), "b": round(last["page"] + last["base"], 4)})
    return blocks, marks


def main():
    d = json.loads(H.DATA.read_text())
    for s in SONGS:
        sid = s["id"]
        if sid in d["items"] and not d["items"][sid].get("deleted"):
            print("already there:", s["rec"]["title"]); continue
        blocks, marks = ([s["lyrics"]], s["marks"]) if "lyrics" in s else read_sheet(s)
        prefix = H.DATA_DIR / "charts" / f"{sid}-{H._b36(int(time.time() * 1000))}"
        subprocess.run(["swift", str(HERE / "render-pdf.swift"), str(s["pdf"]), str(prefix)], check=True, capture_output=True)
        pages = []
        for png in sorted(prefix.parent.glob(prefix.name + "-*.png")):
            img = Image.open(png)
            lum, w, h = H.lum_small(img)
            pages.append({"src": f"charts/{png.name}", "w": img.width, "h": img.height,
                          "rows": H.find_rows(lum, w, h), "trim": s.get("trim") or H.find_trim(lum, w, h)})
        d["items"][sid] = dict({"type": "song"}, **s["rec"], lyrics="\n\n".join(blocks),
                               updatedAt=datetime.now(timezone.utc).isoformat(), chart={"pages": pages, "marks": marks})
        print("added", s["rec"]["title"])
    H.DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
