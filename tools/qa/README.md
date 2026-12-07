# Keel quality check

Run before any change goes to Darren:

1. `node tools/qa/programme_check.cjs` checks every plan session makes sense step by step.
2. `python3 tools/qa/journey_walk.py` walks the main journeys on a phone screen and checks the tap budget.
3. Screens: take a screenshot of EVERY screen the change touches, in BOTH looks (light `keellight` and dark `keel`, set with localStorage `keelLook`). Look at every one yourself first: colours, contrast, button style B, rings in the Keel gradient. Then send Darren all of them, light and dark, labelled. Nothing goes to him that he hasn't seen in both looks.
4. The handover says plainly what could not be tested.

Read DESIGN.md before building anything.

## overlap_check.py (added 6 Dec)
Opens every main screen and every day of the plan (Week and Day view), in Keel and Keel light,
at 360, 390 and 412 px wide, and fails if any text or button sits on top of another.
Run it with every change and in every nightly review. 360 px matters: that's a normal Android width,
and most of our previews were 390, which is how "See the session" landed on top of the session text.

## The full set (6 Dec)
Run everything: `python3 tools/qa/run_all.py` (about 15-20 minutes; `--quick` for a shorter screen check).
Results land in `tools/qa/out/` (summary.txt, plus one file per check).

| Check | What it catches |
|---|---|
| programme_check.cjs | The 16-week programme adds up (sets, pairs, doses). |
| journey_walk.py | A full strength session can be done in 1 tap a set. |
| journeys.py | Morning check-in, editing yesterday, a habit, water, a strength session and a follow-along all save, and are still there after closing and reopening the app (new user, stand-in database). |
| screen_check.py | Every screen, every plan day and the main sheets, in light and dark, at 360/390/412 px and large text (280 px), with sample data, long words and a brand-new user: things on top of each other, text cut off, anything off the edge, text too faint, main buttons not style B, rings not gradient, picks not blue. |
| tap_walk.py | Taps every button on every screen and sheet: page errors, buttons that do nothing, sheets with no close or that won't close, and runs the screen checks on every sheet a tap opens. |
| dates.py | Midnight on a Sunday, month end, New Year, clocks changing: today is right everywhere and nothing breaks. |
| live_check.js | Runs in Darren's own Chrome against the live site and his real data (read-only), nightly. Open the app with `?qa=1`. Rebuild it from live_tpl.js with `python3 tools/qa/make_live_check.py` after changing screen_checks.js. |

Rule: nothing gets previewed or pushed until run_all passes, or the failures are listed for Darren.

| session_rules.py | Every hold gives time to get into position (5 s+) and swap sides (10 s+, Copenhagen 15 s); follow-along floor swaps 10 s+; no plate picture; warm-up only before set 1; a calf niggle takes the jumps out and Koach says why. |
