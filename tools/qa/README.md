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
