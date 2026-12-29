<!-- shared-preferences:start -->
## David's preferences (shared across all of David's apps)

This section is the same in every one of David's app repos. If David states a new general preference
(not specific to this app), add it here, in this file, and commit it. David's Mac copies it to the other repos.

**Who David is.** A guitar teacher and gigging guitarist (he/him) who builds personal and teaching apps with Claude.
Comfortable with tech but not a programmer: explain in plain words, skip jargon, keep replies short and
concrete. Likes to see things working: verify before saying "done".

**How the apps are built and hosted**
- Public web apps on GitHub Pages under the **davyrockett** GitHub account (never an Artifact or a hosted
  service). Live at `https://www.davyrockett.com/<repo>/` (since 2026-10-18; old
  `davyrockett.github.io` links redirect there). The website itself is the `davyrockett.github.io` repo.
- Each app: `index.html` (+ `app.js` / `styles.css` when bigger), `sw.js` service worker for offline use
  with an update banner, `manifest.webmanifest`, `icons/` drawn by `tools/make-icons.py`, a
  `Start <App>.command` for local testing on the Mac, and a README written for David.
- **`move.js`** (since 2026-10-17): every app loads `move.js` as its first script and lists it in `sw.js`
  `ASSETS`. It carries the app's settings over when the apps move from davyrockett.github.io to
  davyrockett.com (plan: `Claude Apps/move-to-davyrockett-com.md`; master copy `Claude Apps/tools/move.js`).
  Keep it; a new app gets a copy with `data-keep` set to its own localStorage key prefix.
- **`suite.js`** (since 2026-10-18): every app also loads `<script src="suite.js" defer></script>` (in `ASSETS` too).
  It shows an "All apps" button when the app was opened from David's app suite (www.davyrockett.com/apps, one Home
  Screen icon for everything; master copy `Claude Apps/tools/suite.js`). New apps get it too. If a new app syncs,
  add it to `SYNCED` in the website's `apps/launcher.js` so the suite's one access key reaches it.
- **`share.js`** (since 2026-10-19): Settings in every app has a **Share** section (the app's link, "Copy link",
  and "Share…" where the device can). Load `<script src="share.js" defer></script>` (in `ASSETS` too) and add a
  `data-share` block using the app's own classes (see `Claude Apps/tools/share.js`). First Frets has its own
  share section with a QR code instead.
- **Every change must bump the version** (`tools/bump.sh` where it exists, otherwise `VERSION` in `sw.js`
  and the matching app version). Without it, installed copies on phones never update.
- Settings (gear icon) always has **Appearance: Light / Dark / Auto** and **Check for updates**.
  Apps open in **Light** unless changed in Settings.
- Design follows David's First Frets app: warm off-white / dark-brown palette, bright orange accent (#F57C14; dark mode #FF9433; David tried his logo orange #E27039, too red) and
  davyrockett grey secondary text (#676767; dark mode #A3A3A3),
  Big Shoulders Display headings, Atkinson Hyperlegible body text, works well on a phone.
- Data lives on the device (localStorage / IndexedDB). Apps whose data must sync between phone and Mac
  use a separate `davyrockett/<app>-data` repo (`data.json`) and an access key pasted into Settings.
  Never commit keys, tokens or anything in `private/`.
- **Publish when done:** commit, push to `main`, and confirm the live site shows the new version.
  End with a brief summary of what changed. David's Mac pulls GitHub changes into its Dropbox copy
  automatically, so pushing is all that's needed.

**Taste**
- Labels and descriptions plain and descriptive. Jokes belong in names (e.g. "Page Fright"), not taglines.
- Keep screens uncluttered: show extra controls only when they're relevant.
- Nothing should jump around: when a control doesn't apply, grey it out in place rather than hiding it, and
  reserve space for things that appear, so other controls never shift.
- **Pop-ups close with a tap outside** (David, 2026-10-31): any settings sheet or pop-up closes when you tap or
  click outside it, and still keeps its own Close / Done button. Forms with typing ask "Discard your changes?" first.
- **No AI voices, ever:** no text-to-speech or synthesised singing in any app. Use written instructions on
  screen, and instrument or synth sounds for audio.
- Commit messages: a short, plain description of the change.
- When renaming or moving an app, keep the old address working with a redirect repo.

**New apps:** create the repo under davyrockett and turn on GitHub Pages; David's Mac downloads new
davyrockett repos into `~/Dropbox/Local/Claude Apps/` automatically. Give each new app its own CLAUDE.md
with this section (copy it from any other app) plus an "## This app" section.
Also add every new app to David's unlinked app list, **www.davyrockett.com/apps** (`apps/index.html` in the
website repo, `Claude Apps/website`): icon, name and one-line description, in the right group.
<!-- shared-preferences:end -->

## This app

**Memory Lane Songbook**: David puts it on the TV in memory-care homes when he performs (guitar, live; the app makes
no sound). Residents choose a song from a list; the lyrics then scroll by in huge text. Live: https://www.davyrockett.com/memory-lane/
Local test: port 8774 (`memory-lane` in daily-practice's launch.json, or `Start Memory Lane.command`).

- **Set-up David chose (2026-10-15):** the TV's own web browser with a keyboard (sometimes a mouse), reliable Wi-Fi,
  medium TV with people sitting close. Several facilities, no per-group tracking. Public GitHub Pages is fine for the lyrics.
- **Flow:** Welcome (day, date, season, "Hello! My name is David."; ⌂ button or Home/Esc on the song list returns here) → song list (no heading; big tiles: title, artist · year; "All songs A–Z" + group chips, then a second row of automatic decade chips from each song's year (`DECADES` in app.js),
  Tab cycles groups) → title card (fun facts, F = next fact; "Listen for…", L = reveal/next; both also clickable) →
  Enter → countdown (Settings: 3/5/8/12 s) → **slow autoscroll** (David's hands are on the guitar, so it scrolls by itself)
  → "Let's talk" questions appear automatically 4 s after the end (←/→ step, Enter = next song).
- Lyrics: small clickable control bar at the bottom (Songs, Restart, Pause/Play, Slower/time/Faster, Size, Colors,
  Questions) that fades to 28% while scrolling and comes back on mouse move/key/pause; thin progress line at the very bottom.
  **Mouse pointer (2026-11-06, David: "the pointer disappears sometimes" on a TV in Chrome):** it hides only when the
  bar fades (same 3.5 s timer, `quietSoon`), never while the mouse rests on the bar (`onBar`, iPad taps ignored), and
  any mouse move or click brings both back. It used to vanish after 2 s on its own, even under the mouse on a button.
  Keys: Space pause/resume (click on the words too), ↑ faster / ↓ slower (10% each, saved per song), ←/→ jump, Enter
  questions, Esc back to the song list. Talk screen: Enter always = next song; "Sing it again". Songs sung today get
  "✓ Sung today" on their tile (`ml.sung`, resets each day). Scroll time = `seconds` for the whole song; on a device without the key, ↑/↓ tweaks are kept only on
  that device (`ml.speeds`). David said he'll adjust the speeds himself; the starting values were Claude's guesses.
- Colors: Cream / White on black / Yellow on blue / Auto; **C** cycles them anywhere. Lyrics size Smaller/Normal/Bigger.
- Choruses: a section whose first line is `[Chorus]` is drawn in the chorus color with a small "Chorus" label. "(CHORUS)"
  shorthand from David's file was written out in full.
- **Data:** public repo davyrockett/memory-lane-data, `data.json` (`{app, format, items}`; `song` records + one `settings`
  record with the group order; newest `updatedAt` wins; deletions `{deleted:true}`). Edit songs in the app (Settings →
  Edit songs); saving for every device needs David's access key (memory-lane-data, Contents read+write) in Settings. Without
  a key, devices just show the published list (a device with unsaved local edits keeps them).
- **Lyrics source:** `~/Dropbox/Local/Resounding Joy/Elder Care/Classic Songs Lyrics.pages`; facts and conversation starters
  from `Classic Song Facts.pdf` there (a few PDF facts were corrected). `tools/import-lyrics.py` + `tools/song_info.py`
  built the starting list; don't rerun it (it would overwrite edits made in the app). Never retype song lyrics by hand:
  read them from David's files with a script.
- Written for older smart-TV browsers: plain `var`/functions in app.js, no `?.` or `??`.
- **Lyrics: one section at a time (default since v6, 2026-10).** At his first gig David found autoscroll hard to follow,
  so now each verse/chorus fills the screen and he presses to go on (he plays from a MacBook on HDMI, mirrored, so he
  sees the same screen; a foot pedal or presenter clicker works because they send keys). Forward: Space, →, ↓, Page Down,
  Enter, a click or tap, swipe left; back: ←, ↑, Page Up, Backspace, swipe right; Esc = song list. Held keys don't repeat.
  Verses over 5 lines are split into even pages; text starts at `STEP_SIZE` vw and shrinks to fit, and shrinks up to 25%
  more rather than break a line mid-phrase (not on phones). The faded line at the bottom previews the next section.
  Past the last section → questions. Autoscroll is still there: Settings → "Moving through the words" (`ml.mode`).
- iPad/iPhone (v6): usable, not the main target. Phones get one swipeable row of group buttons, a wrapping control bar,
  and the bar never fades on touch screens.
- Song list by width (v8): over 1100px 3 columns; 560–1100px 2 columns with wrapping group buttons; under 560px 1 column
  with the group buttons in 2 rows that swipe sideways. Group buttons always show at least 2 rows.
- **Size button in the section view (v7):** toggles one ↔ two sections per screen (pages 1+2, 3+4…; `ml.per`), labelled
  "Aa Smaller" / "Aa Bigger"; keeps your place when switched. In autoscroll it still cycles the text size.
- **TV link (v12, `remote.js`):** the TV's own browser shows the app ("📺 Use as TV screen" on the welcome screen) while
  David's laptop/phone/iPad ("🎛 Control a TV") shows the same screen and drives it, no cable. No code to type
  (v14, David's request): every device uses the fixed link name `ml` (`LINK_CODE` in remote.js); role `ml.link-role` is remembered. Every linked device
  sends its whole screen state on each change and copies what it receives (last press wins; TV keys work too).
  Relays (free, no account): MQTT over WebSocket, EMQX `broker.emqx.io:8084` then HiveMQ `broker.hivemq.com:8884`
  (no daily limit; state is retained so late joiners catch up, ignored if over 30 min old; the TV publishes signed
  `on:<id>`/`off:<id>` presence + last will so the remote shows "TV linked"). Backup when MQTT can't connect: ntfy.sh
  over port 443 (only 250 messages/day per IP, checked 2026-10-16 at ntfy.sh/v1/account). Library: `vendor/paho-mqtt.min.js`
  (Paho 1.1.0, cdnjs). Linked devices always use the section view. On the TV the control bar hides and only a small red
  dot shows if the link drops. Topics: `davyrockett-memory-lane/<code>/state|tv`, ntfy `davyrockett-memory-lane-<code>`.
  Messages carry only screen/song/section/colors. Tested with two browser tabs (both directions, late join, backup,
  mixed relays); not yet on a real smart TV.
- **TV follows the song-list scroll (v24, David's request):** scrolling the list on the remote scrolls the TV's list.
  Sent as the song at the top + how far into it (`top`/`off`), or `top: ''` / `end: 1`, so different screen sizes
  line up. Only scrolls done by hand count (wheel/touch/keys/scroll bar), a few updates a second (slower on ntfy),
  and a scroll copied from the other screen is never sent back. A received list state no longer rebuilds the tiles
  unless the group or order changed (rebuilding jumped back to the top). Tested with two tabs on a private link name.
- **Two sections per screen is the default (v14, David's request):** every song opens with two per screen; "Aa Bigger"
  switches to one for that song only (`openStep` resets `ml.per` to 2).
- **Shuffled song list (v15, David's request: residents always picked the A songs because they came first):** "All songs"
  and every group show a mixed-up order, reshuffled each time the list opens from another screen; songs sung today
  go to the end. The "A–Z" chip keeps alphabetical order for finding a requested song. Order = `mixKey(id)` from
  `shuffleSeed`; the seed travels in the TV-link state so a linked TV shows the same order.
- **A touch of colour (v17, David: "super tasteful and neat"):** each group has a soft colour (`GROUP_COLORS` in app.js;
  new groups get a spare one; decades slate blue): a dot on its button (pale tint when selected), a stripe down the left
  of its songs' tiles (the open group's colour, else the song's first group), a pale tint on the title-card panel
  (Listen for… is always soft blue); a small six-colour stripe under the app name on the welcome screen; the progress
  line is a gentle gradient. Lyrics stay plain. Yellow on blue keeps its own high-contrast text colours.
  The selected tile (v18) is framed inside the tile in its own colour (the orange outside outline clashed and got clipped).
- **Slide editor (v19, `slides.js`):** ✎ Edit in the song's control bar opens a slideshow editor on the current slide
  (MacBook-oriented). A song can carry `slides` (list of texts, one per screen, lyrics format: blank line = gap between
  verses, `[Chorus]` line marks one); songs without it keep the automatic layout, and the editor starts from the
  automatic small-mode screens. Editing is a plain textarea over a "mirror" div (same font/size/wrapping, transparent
  textarea text) so typing, selection, copy/paste work normally and choruses show coloured. Return = new line,
  Shift+Return = split slide at cursor (stays chorus if inside one), Backspace at start = join onto previous,
  Option+↑/↓ = prev/next slide, Esc/Done = back to singing on that slide. Buttons: New slide, Repeat slide (separate
  copy, David's choice), Chorus toggle (verse at cursor), Move up/down, Join with next, Delete, Undo (structure
  changes), Reset to automatic. Drag thumbnails to reorder. Sized like the TV in small mode (16:9 frame, same fit
  rules). Saves 0.8 s after a change (also rewrites `lyrics` from the slides). With custom slides, Aa Bigger/Smaller
  only changes text size (×1.35 start). TV link: editor screen isn't shared; a linked TV fetches newer song data
  (`s.u` = song updatedAt) before showing an edited song. Edit songs page shows a note on songs with custom slides.
- **Chart on the remote (v25, `chart.js`, David's request 2026-10-30):** when linked as the remote, a song with a chart
  shows David's chart (PDF or photo) instead of the words, while the TV keeps the words. Tap right half = next, left half
  = back (click events, so scrolling the chart isn't a tap); a flash arrow confirms. An orange band shows the chart lines
  for the TV's current screen; the chart scrolls to keep it in view. Top strip: title · n of N, capo pill, ✎ Mark,
  "TV now" / "Next" first lines.
  **View picker (v26):** "🎸 Chart | 📺 TV | ◫ Both" in the control bar (only on the remote; `ml.chart-view` per device:
  unset = chart, `words`, `both`). Every song opens on the chart (`openStep` wrapper clears `words`); "Both" stays until
  changed. Both = chart on the left 58%, the TV's words on the right 42% (`#lyrics[data-chart="both"]`, "On the TV"
  label, `.cv-now` hidden); only when sideways (`sideways()`: wider than tall and ≥ 900 px), otherwise the button is greyed
  and the chart shows. In Both, `fitStep` may shrink the words to half size so lines break like on the TV.
  **Two-up (v27):** sideways on 🎸 Chart with a chart of 2+ pages, `.cv-pages.two-up` shows the pages two across (CSS grid).
  Sideways on 🎸 Chart with a one-page chart (v28): shown as Both (`chartMode` → 'both'), but the Chart button stays lit (`pickedView`).
  Never shown on the TV or an unlinked device. Chart view isn't part of the shared screen state.
- **Chart data:** song `capo` (text) and `chart: { pages: [{src, w, h, rows}], marks: [...] }`. Pages are pictures in the
  data repo's `charts/` folder (new file name on every upload; a replaced chart's old files are deleted, best effort),
  shown from raw.githubusercontent.com and cached by sw.js (`memory-lane-charts`). A PDF becomes 1600-px-wide PNGs via
  pdf.js 3.11.174 (`vendor/pdfjs/`, loaded only when adding a chart, not in ASSETS); a photo becomes a 1600-px JPEG.
  `rows` = lines of music found on the page (ink rows joined across gaps under 1% of the height). `marks[i]` belongs to
  page i of the lyrics view (`st.pages`, from `stepPages()` in app.js), so marks work with one or two sections per screen;
  `{a, b, note}` count pages (1.25 = page 2, a quarter down). Two sections on one screen show both marks, joined where they
  overlap. Adding a chart needs the access key (it uploads straight away). Changing the lyrics/slides can shift marks.
- **Marking screen (`#chartmark`):** one section at a time; first tap = first line, second tap = last line (same line again
  for one line), then Next (no auto-advance: David needs time to type a note). Taps snap to `rows`; the first tap also
  takes thin rows just above (chord names, ending brackets) within 1.5%. Other sections' marks show grey with numbers.
  Opened from Edit songs (starts at the first unmarked section) or ✎ Mark on the remote (returns to the same screen and
  sections-per-screen, so the TV doesn't move).
- **Notes on the chart (v40, `ink.js`, David's request 2026-11-13: "annotate my chord charts"):** screen `#chartink`,
  opened by ✏️ Notes in the remote's chart strip (starts on the page with the orange band; Done returns to the same
  screen via `backFromChart`, shared with the marking screen) or Edit songs → "Notes on the chart…". One page at a time:
  whole page when it's at least 75% of the usable width (upright iPad), else across the width (max 1000 px) and it
  scrolls. Tools: red/blue/black pen (5 px), yellow highlighter (34 px, 45%, multiply), typed text (46 px, Atkinson
  bold, single line; tap typed words to edit, empty = delete; placed on `click` so the iPad keyboard opens), stroke
  eraser (removes whole items, swept along the path). Undo/Redo (⌘Z / ⇧⌘Z), Clear page (tap twice), ←/→ pages, Esc = Done.
  Last tool/colour per device (`ml.ink-tool`). Touch: one finger draws, two fingers scroll (manual pan, the sheet is
  `touch-action: none`); once a Pencil (`pointerType 'pen'`) has touched it, fingers only scroll (palm rejection).
  Data: `chart.pages[k].ink` = items in saved-picture pixels (so trim changes don't move them):
  `{k:'pen'|'hl', c, w, p:[x0,y0,x1,y1…]}` (simplified, RDP 1 px) and `{k:'text', c, s, x, y, t}` (baseline-left).
  Drawn as an SVG over the page by `inkSvg()` in chart.js (`chartPage()`), so it shows in the chart view, two-up, Both and
  the marking screen. Saves 1.5 s after a change and on Done; replacing a chart drops the notes with the old pages.
- **TV refetch fix (v25):** a TV that sees a newer song version (`s.u`) fetches it only once per version (`link.tried`),
  then shows what it has; it used to refetch in a loop when the new version wasn't on GitHub yet.
- Over the Rainbow was given its chart (from `Resounding Joy/ARC Adults/Somewhere over the Rainbow Capo 4.pdf`), capo 4
  and marks by Claude on 2026-10-30. The "Tag" mark on the last section was Claude's guess.

- **One TV address (2026-10-30):** www.davyrockett.com/tv (website repo `tv/`) opens this app as its TV screen when
  David's iPad has 📺 TV on and is in this app: the TV page sets `ml.link-role` to `tv` and loads the app in a
  frame; `/tv/mirror.js` (loaded by suite.js) calls `linkStart('remote')` here once the page has loaded. This app's
  own link (`ml`) does the rest. Tapping "On TV" to stop also calls `linkStop()`.
- **TV presence fix (2026-11-06):** the TV screen's `on:`/`off:` (topic `/tv`) carry a per-connection name
  (`link.cid` = `<me>.<n>`), and the TV re-says `on` when it sees any other `off` (a late last will from its own old
  connection, or the TV screen inside www.davyrockett.com/tv closing when David switched apps). The remote ignores an
  `off` from an unknown TV for 8 s (`link.offTimer`) while the TV screen starts up. It used to show "TV not connected"
  while everything worked.
- **Holiday songs (v41, 2026-11-18):** 11 Christmas songs in a new "Holidays" group (red, `GROUP_COLORS`), added by
  `tools/add-holiday-songs.py` from David's charts in `Resounding Joy/Elder Care/Charts/Holidays` (words read from the
  PDFs, red chord lines dropped, a bigger gap on the chart = new section; charts rendered by `tools/render-pdf.swift`,
  rows/trim as in chart.js, one mark per section from the words' positions). Facts, Listen for… and questions are
  Claude's. Only Jingle Bells has a `[Chorus]`; choruses written once on a chart show once on the TV.
- **Holiday songs on/off (v42, David: "a separate section so they can be easily included or not depending on the
  season"):** Settings → Holiday songs: Auto (in the list Nov 15 – Jan 6) / Always show / Hide. Saved as `holidays` in the
  shared settings record (so every device agrees; needs the key to reach other devices). When off, songs in the
  `HOLIDAY_GROUP` are left out of every list and the group button is hidden (`shownSongs`/`shownGroups`); Edit songs
  still shows them. The list state over the TV link carries `hol`, and the receiving device follows it (`linkHol`,
  cleared when this device's own setting is changed). Song Party has the same (group "Holiday Songs").
- **Holiday songs only in their own group (2026-11-19, David):** never in All songs, A–Z, decades or any other group (Blue Christmas is in Elvis too, but shows only under the holiday group). `listSongs()` filters by `isHoliday(x) === (group === HOLIDAY_GROUP)`; the Auto/Always/Hide setting still decides whether the holiday group button shows.
- **Holiday songs from lead sheets (2026-12-29):** Have Yourself a Merry Little Christmas and The Christmas Song, added by
  `tools/add-lead-sheet.py` from David's music-notation PDFs (syllables under the notes joined at the hyphens, lines and
  sections cut by word counts in `layout`, one mark per section). Use it for other Sibelius lead sheets: add an entry to `SONGS`.
  Auld Lang Syne (a picture PDF from forScore) is in there too, with its public-domain words typed in and marks placed by eye.
