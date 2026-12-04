# Keel quality check

Run before any change goes to Darren:

1. `node tools/qa/programme_check.cjs` checks every plan session makes sense step by step.
2. `python3 tools/qa/journey_walk.py` walks the main journeys on a phone screen and checks the tap budget.
3. Screens: take a screenshot of EVERY screen the change touches, in BOTH looks (light `keellight` and dark `keel`, set with localStorage `keelLook`). Look at every one yourself first: colours, contrast, button style B, rings in the Keel gradient. Then send Darren all of them, light and dark, labelled. Nothing goes to him that he hasn't seen in both looks.
4. The handover says plainly what could not be tested.

Read DESIGN.md before building anything.
