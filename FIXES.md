# Keel fix list (banked, push together)

Darren notes glitches as he uses the app. Each one is fixed and tested here, committed but NOT pushed, until he says "push".

| # | Noted | Glitch | Status |
|---|-------|--------|--------|
| 1 | 2 Dec | Scan the class board only opens Photos. Needs Camera and Photos. | Pushed 2 Dec |
| 2 | 2 Dec | Plan > Week: tapping a day is glitchy (page jumps, today and the tapped day both outlined, ticks redraw) | Pushed 2 Dec: only the tapped day is outlined, cards no longer re-animate or jump on a tap |
| 3 | 2 Dec | First open of the day: two Check in buttons on Today (top and bottom) | Pushed 2 Dec: Koach's card no longer acts as a second Check in (the habits row still has its Check in tick) |
| 4 | 2 Dec | Gains: explain how the % numbers are worked out, in plain words | Pushed 2 Dec: "How is this worked out?" in Koach's card |
| 5 | 2 Dec | Koach's other recommendations open long and take over the screen; need a tidier way, like the gains part | Pushed 2 Dec: gains show, the rest folds into "More from Koach", Close at the bottom |
| 6 | 2 Dec | Plan > day > See the session on today's Hyrox class just opens and closes, won't go in (Today > Session works) | Pushed 2 Dec: See the session now opens the session |
| 7 | 2 Dec | Planned session: warm-up written twice (list, then a separate dropdown) | Pushed 2 Dec: the warm-up routine folds out of the Warm-up line |
| 8 | 2 Dec | Only one thing per day; coaches add training plus a meeting, elite athletes train twice | Pushed 2 Dec: add a second session from the day; team events show too; second tag in week and month |
| 9 | 2 Dec | Today shudders when you come back to it (Koach card jumps) | Pushed 2 Dec: Koach's overview refreshes its own card only |
| 10 | 2 Dec | Recover: heat and cold log on top; header too wordy and cold | Pushed 2 Dec: heat/cold card gone (log it from the grid), header "Recover your body and your mind." |
| 11 | 2 Dec | Me tab thrown together | Pushed 2 Dec: grouped into Plan, Connected, App, Help, Account with a proper header |
| 12 | 2 Dec | Koach's card still stretches the page; Close hard to see; overview points all stay open | Pushed 2 Dec: Koach opens as a pull-up panel with a big close; points and notes open one at a time |
| 13 | 2 Dec | Plan > See the session on a finished class: can't snap the board or add exercises | Pushed 2 Dec: Snap board, Photos and Exercises buttons on the finished session |
| 14 | 2 Dec | Me: Your goals and Your plan overlap | Pushed 2 Dec: plan panel gone, rebuild kept as a row under goals |
| 15 | 2 Dec | Day card: "Add a second session" text over "See the session" | Pushed 2 Dec: second-session row sits below the card |
| 16 | 2 Dec | "Done" written out instead of a green tick | Pushed 2 Dec: green tick on the day card |
| 17 | 2 Dec | Today Session tile should tick when done; 1 of 2 when there are two | Pushed 2 Dec |
| 18 | 2 Dec | Rest of today too hidden; want "I have chicken fillets, what should I eat?" | Pushed 2 Dec: Rest of today card at the top of Food showing the gap, with "I'll eat…" and "What's in my fridge?" (suggests a dish, shows macros and vitamins with it, log it or ask for another) |
| 19 | 2 Dec | Card on Food not wanted; keep the button under the rings, a bit more obvious, called What to eat; one flow with Something else | Pushed 2 Dec |
| 20 | 2 Dec | Spoken text cut off at 1.5 lines in the box | Pushed 2 Dec: box shows 3 to 4 lines, then scrolls (also fixed for every text box in a panel) |
| 21 | 2 Dec | From HubFit: log a recipe in one tap | Pushed 2 Dec: heart a dish in What to eat to save it; "Your dishes" row at the top, tap one, Log it |
| 22 | 2 Dec | From HubFit: tickable habits | Pushed 2 Dec: Koach picks with their % at the top of Change (they come first each day), "+11%" tag on the tile, water and number habits show progress, add your own (tick it off, or count it with a target), day run in the header |
| 23 | 2 Dec | From HubFit: voice notes | Pushed 2 Dec: mic in Messages on the coach dashboard and in the app; words written out live as you talk and shown under the note; play with progress. Needs supabase/voice.sql run once before it works for real teams |
| 24 | 2 Dec | What to eat: dish gone when you come back into the app | Pushed 2 Dec: today's dish and what you said are kept for the day (shows "Logged today" once logged) |
| 25 | 2 Dec | Want the dish as a Keel-branded one-page PDF to save or send | Pushed 2 Dec: "Recipe card (PDF)" on the dish; shares from the phone or saves to files |
| 26 | 2 Dec | Exported report all over the place, not on brand | Pushed 2 Dec: same Keel template, all charts, no tables: summary page, then a page each for sleep and how you feel, food and drink, training and work, and niggles if there are any. Dates along every chart. Page 2 is Koach's take: verdict, summary, 4 numbers against the period before, what worked, where to focus, a plan for the next two weeks, one thing to watch. Excel still has the raw numbers |
| 27 | 2 Dec | Monthly report pushed by Koach | Pushed 2 Dec: from the 1st to the 14th, one small line in Koach's banner ("Your November report is ready"); open Koach and there's a slim row with a Download button. Last 3 months on the Export screen. Needs 7+ days logged in the month |
| 28 | 2 Dec | Koach a bit lost, needs more Keel colour | Pushed 2 Dec: soft gradient edge on Koach's banner, "Koach" line in gradient, colour marks on the panel's section labels, report row tinted |
| 29 | 2 Dec | Buttons not clearly tappable across the app | Pushed 2 Dec: every text link with › is now a tinted pill with an outline (Lock in tonight's plan, How is this worked out, How we work it out, Add my food, Change...); collapsible sections get a round arrow button; works in Keel and Keel light |
| 30 | 2 Dec | Log a niggle (and feeling unwell) without going through the check-in | Pushed 2 Dec: small + on the Balance ring (same as Food and Drinks) opens "How's the body?": Something sore (where, side, 1 to 10, note; still sore from yesterday in one tap) or Feeling unwell (what's wrong, how bad, anything taken; I'm feeling better). Nothing added to the Today page |
| 31 | 2 Dec | Download PDF won't open on the phone | Pushed 2 Dec: PDF is made first, then a "Your PDF is ready" bar with Share / Save and Open. The tap gives the phone the go-ahead it needs (the share was being blocked after the wait) |
| 32 | 2 Dec | One way to pick things across the app | Pushed 2 Dec: niggles on the body map (same look as the Body map tab; side from where you tap; joints for knee, ankle, foot, neck) with a green-to-red slider; unwell as icon tiles and tap-any medicine cards; sleep as one drag bar with a moon and a sun in quick and full check-in (no "Same as last night" button, it starts at last night's times); phone away as a one-handle bar; every list pick is blue with a tick (check-in, Export, habit picker, goals, appearance); every 2-to-4 choice is the same grey switch; every slider the same. Keel and Keel light |
| 33 | 2 Dec | Paint the hours of your day (option B) | Pushed 2 Dec: pick Farm, Desk, Driving, Family, Trade (More: On feet, House, Rest) then swipe across the hour boxes 05 to 22; tap a painted hour to clear it. Totals underneath, how hard the physical work was, mentally tough hours. Saves the same hours and blocks as before, so load, body map and reports carry on. Opens from the check-in's Yesterday's work ("Paint yesterday's hours") and replaces the old Your day editor |
| 34 | 2 Dec | Coach dashboard: same consistency as the app | Pushed 3 Dec: every tab row and toggle is the same switch (grey track, picked one solid); dropdowns are matching pills with a blue arrow; player and group lists and "Tell the players" are picks (blue with a tick); Back and › links are tinted pills; calendar + buttons are clear circles; Koach cards get the gradient edge and mark, Koach tab gets a gradient dot; new event times are a drag bar (start and finish). Keel and Keel light |
| 35 | 3 Dec | Phone away bar showed a red box when not set; Mobility follow-along underlined like a web link | Banked, not pushed: phone away sits plain until you drag it; card links never underline |
| 36 | 3 Dec | One Koach on Today | Banked, not pushed: Koach's read and Koach's overview are one card with one gradient edge; overview is a slim row under a fine line |
| 37 | 3 Dec | Learn "24 of 24 done" counter pointless | Banked, not pushed: counter removed |
| 38 | 3 Dec | Recovery logging: quick, after the fact, with context | Banked, not pushed: tap a tile (new: Hot bath) and a sheet opens at now (drag back if earlier); how long on a slider sized for the type (ice bath 1 to 15 min); roughly how cold or hot (ice bath 0 to 15°C, sauna 60 to 100°C, bath 36 to 42°C). Saves time of day, rest day or training day, and how long after a session. Logged chip shows min, °C and time. Koach's take and the monthly report now read recovery by context and balance the next day |
| 39 | 3 Dec | Food "Today so far" too busy; meal plan nudge card at the bottom | Banked, not pushed: How we work it out is a small i by the title, fasting is a quiet line under it, What to eat is the main button. The meal plan card is gone; the Meal plan button gets an amber dot and "Ends today" |
| 40 | 3 Dec | Ask Koach bar taking space on Today | Banked, not pushed: bar removed from Today; small Ask button in Koach's card; the ask box sits at the top of Koach's dropdown |

## 41. Plan tidied (3 Dec, pushed)
- Week and Month tabs coloured like Food's (sky and violet). Routes removed.
- Koach note at the top of the day: looks at niggles, yesterday's session and what's next (e.g. "If the left calf is still sore tonight, swap Friday's threshold for an easy run or a strength session"). Replaces "Rest day / Log anything you did below".
- The session's exercise list folds behind "See the session".
- "Add a second session" reads "Add a session" on a rest day.
- Month: colour bars instead of text tags, no bar on rest days, green dot for Team S&C, gradient ring on today, a legend underneath.

## 42. Today left alone, Food card trimmed, Plan top calmer (3 Dec, pushed)
- Today: Koach card back to its live size. Ask is a small round icon in its top corner. Tap it and it starts listening straight away; when you stop talking it sends the question and the answer comes up in the Ask sheet. No ask bar inside Koach's dropdown.
- Food: "Today so far" title gone. Yellow Fasted pill top left, small "i" top right (how we work it out). What to eat a size between old and last proposal.
- Plan: Team S&C is one slim line, tighter gaps, Koach note same style as Today (K avatar), max 3 lines, tap to see all. Shorter wording.
- (42b) Fasted pill quieter: just "Fasted 11.9 h", no times, thin amber outline. Plan top: even 12px gaps between Team S&C, Week/Month, Koach and the session. Ask sheet: listening button in Keel gradient with a pulse, "Clear these" a plain link.
- (42c) Koach always shows the AI sparkle (Today card, Plan note, Ask icon, Ask sheet header and Ask button). Talking to Koach uses the Keel gradient: Speak has a gradient outline, and goes full gradient while listening.
- (42d) Today Koach: dropdown arrow moved to bottom right so it isn't crowding the Ask sparkle. DESIGN.md added: Darren's standing design rules.

## 43. Prototype 3 label removed, coach dashboard Koach sparkle (3 Dec, pushed)
- 'Prototype 3' gone from the header, loading screen, sign-in and browser tab.
- Coach dashboard: Koach cards, the Koach suggestions tab and Koach buttons carry the AI sparkle.

## 44. Check-in cleaned up, effort per kind of work (3 Dec evening, pushed)
- "Yesterday" row at the top of both check-ins opens paint the hours, and shows the totals once done. The old "Yesterday's work" section, "Set up your work day" and the bottom "Yesterday: work, driving, family" button are gone.
- "Say it instead" gone. "Anything off?" gone from the quick check-in.
- Niggle or injury and Feeling unwell are two matching tiles side by side (niggle first), showing what's logged. Feeling unwell comes back to the check-in after saving.
- Phone away bar ends at your bedtime and moves when you move the moon; scale is the 5 hours before bed.
- Paint the hours: pick a kind of work and how hard (Farm: Light tractor/feeding, Steady fencing/dosing, Hard shearing/lifting; Trade light/steady/hard; Family Sitting/Active; On feet; House). Remembered per kind. Hours show it; saved per block, feeds load.
- (44b) Both check-ins now identical: Yesterday, Heart rate (beating heart, replaces "Morning pulse"), Last night with phone away in both, "Fell asleep straight away" tick and "Woke in the night" No/Once/More (replaces the four-option questions), how you feel, Injury and Unwell tiles. Heart rate sheet: big heart beats at your number, heart inside the 60-second count, opens on the right "where are you" for the time of day. Effort: Desk Easy/Stressful (stressful counts as mentally tough), Family Relaxed/Active, Trade Light/Heavy, driving none; effort line is small and quiet.
- (44c) One check-in: sliders version gone; editing a day uses the same screen with day tabs (feel filled from the old sliders). Training added to paint the hours (Pitch, Gym, Run, Class), marks the time only so a logged session isn't counted twice. Heart rate screen rebuilt: In bed / Lying down / Sitting switch, tap the heart to start a 30-second count (doubled), screen kept awake, beeps and buzzes at the end, then type the beats; or type a watch reading. Check-in heart icon now matches the others (tinted circle, pulse heart).
- (44d) Heart rate screen: thin Keel-gradient outline heart (pink to blue), smaller, no pink fill; ECG line on the start screen; numbers in normal text colour; buttons centred.

## 45. Supersets in the step-by-step session (4 Dec, pushed)
- BUILT: overview first with Start at the top and every set tappable to fix; supersets run round by round (A1, A2, rest, A1, A2...); "Now A2 · no rest" between the pair, rest ring after the round, "Then ..." line on every step; extra round of an uneven pair done on its own and said so; Back and "All sets" on every step; each-side holds run left, switch, right; Bodyweight said plainly with "+ Add weight"; sprints just Done; weight with − / + buttons; style B buttons; resumes where you left off. Not built yet: one tap from Plan straight in, how-to playing inside the app.
- Strength sessions with supersets (A1/A2 etc.): the step-by-step runs all sets of A1, then all sets of A2, so you go back and forward.
- Should flow round by round: A1 then A2, set complete; A1 then A2, set complete; and so on until the superset's sets are done, then move to B.
- Step-by-step doesn't show what's grouped: you can't tell if B is on its own or part of B1/B2 done together. Show the group up front (e.g. "Superset B: B1 + B2, 3 rounds") and where you are in it.
- You can't go back: a wrong tap on Log or Next (e.g. logs 0) can't be edited. Need a Back step and the ability to tap any logged set to fix it.
- Rest timer is wrong way round: it ran between A1 and A2 (a superset, should go straight on) but doesn't run between sets where it should. Rule: superset = no rest between the paired exercises, rest timer after each full round; straight sets = rest timer after every set. Every step should say which it is: "Superset: straight to A2" or "Rest 90 s".
- Overview shows B1 and B2 (reads as a superset) but B1 has 3 sets and B2 has 2, so they can't alternate. Plans must be consistent: paired exercises get the same number of rounds, or aren't labelled as a pair. If counts differ, say plainly what to do (e.g. "B1 three times, B2 twice: do the extra B1 on its own at the end").
- Design for someone who's wrecked mid-session: one clear instruction per screen, big text, no working things out. E.g. "Round 2 of 3 · B1 Split squat · 8 each leg", then "Now B2 · no rest", then "Rest 90 s".
- "Each side" timed holds (e.g. Copenhagen plank 20 s each side): the timer only ran one 20 s then went to rest. Should run left 20 s, "Switch sides" (short beep, no rest), right 20 s, then rest. Applies to every "each side / each leg" timed exercise; the screen says which side you're on.
- Bodyweight exercises (e.g. calf raises) show no weight box, which leaves you wondering. Say it plainly: "Bodyweight" on the step. Allow adding weight if you choose (e.g. holding a dumbbell), off by default.
- Proposals sent 4 Dec (mockups): one tap from Plan to the exercises (drop "See the session"), grouped overview with rounds and rests, one instruction per step, superset flow, rest after rounds, each-side holds, how-to playing inside the app, resume after reload, big button style options A-D (recommend B: white with Keel gradient edge and glow, used for every main action).
- Big button style chosen (4 Dec): B, white with the Keel gradient edge and soft glow, for every main action.

## 46. More from 4 Dec (banked, built 4 Dec, waiting for push)
- BUILT: drink button (droplet) in the Food log row, one tap to drinks. Follow-along: first move waits for "I'm ready"; get-ready time 10/15/25 s (default 15); new moves get 10 s more and "New move: have a look, then get into position" with the cues and body shown; voice slower on new moves; "I'm ready, start now" to skip the wait; ring in the Keel gradient, bigger numbers, Pause in style B.
- Food: logging lunch then a cup of tea means leaving Food for Today to get to drinks. Drinks should be reachable from inside Food (e.g. a drinks row or + on the meal).
- Recovery/yoga follow-along: setup time before the first move is too short and the voice talks fast when the moves are new to you. Longer, adjustable get-ready (with "I'm ready" to start), slower first-time cues, and a preview of the move before the clock runs.

## 47. Koach sees every part of the app (4 Dec, pushed)
- BUILT: Ask Koach now gets every logged field for the last 7 days (sleep, check-in, heart rate, weight, niggles, unwell, painted hours, work hours, steps, habits, recovery, mobility, food totals, drinks, training logs with every set, Hyrox, team S&C) plus the next 7 days of plan. Told to answer any question from it and never say he can't see something that is logged; supplement steps only for supplement questions. Not covered yet: team messages, and the "More from Koach" card still uses its own shorter summary.
- Asking Koach about an area sometimes fails because he can't see it. Koach must be able to read everything logged: training, sessions and sets, food, drinks, sleep, recovery, niggles, unwell, painted hours, habits, check-ins, heart rate, team S&C, messages. Audit what Koach's prompt is given and fill the gaps.

## 48. Batch A from the app review: things that were broken (5 Dec, pushed)
- Edit on the Checked in screen opens the new Edit check-in sheet, not the old long one.
- Edit check-in keeps the logged bed and wake minutes (23:39 stays 23:39).
- Heart rate row shows the logged bpm; Yesterday shows typed hours when nothing is painted.
- What to eat counts to the same target as the rings.
- After a jump from All sets, "Then ..." and Done follow the next open set; rest goes back to the right set.
- Morning check-in starts with nothing ticked when the night isn't logged.

## 49. Batch B from the app review: flow (5 Dec, pushed)
- Weights start at the last weight lifted (from the session or your logs), then the planned weight.
- Warm-up comes first: a "Warm-up first" row on top of the session, and first on the plan card.
- Plan > See the session opens the session overview (strength) or the session card in a sheet (runs, classes). No old day page.
- Plan Koach note follows the picked day; the week label follows the picked day and the week you swipe to.
- Food Patterns opens inside Food; "Start here: what food can you get?" card gone.
- Balance ring opens a Balance sheet.
- Weather has a "Use my location" button.
- "Me" button and "Your work days" gone.
- Progress sub-tabs have short labels.
- Not done yet: cutting Progress down to charts and one-line summaries (bigger job, next round).

## 50. Batch C from the app review: design rules (5 Dec, pushed)
- Style B on every main button (Done, Save, Send feedback, Start follow-along, Suggest something, Get my overview, Pair, coach Create team and Download review slides).
- Keel gradient on the check-in balance ring, Food macro rings and the coach player and squad rings.
- Picks are blue with a tick: habit ticks, how-you-feel (now real faces).
- Anything that talks to Koach is the gradient: Ask, Speak in Ask Koach and What to eat; sparkle on What to eat.
- Small "i" top right instead of "How is this worked out?" text buttons.
- Resting heart rate is a thin gradient outline heart.
- One arrow style on You; Drinks lines wrap; Supps is a normal card with a tinted pill; Type it header matches other sheets.
- Week tags readable in light and dark; 12px gaps on Recover; "Before niggle" header.
- Coach dashboard on a phone: four tabs and More, calendar controls on their own rows, restriction pills wrap.
- Still to do: follow-along body figures, chart end labels sitting on the dot, Learn link as a pill, coach Appearance picks.

## 51. Batch D from the app review: wording (5 Dec, pushed)
- "1 minute"; "20 m at 90%"; RPE in plain words ("4 reps, hard (2 left in the tank)").
- Superset cues drop the rest line (the timer handles rest).
- Checked in: one header; Heart rate, Phone away, Farm Steady, Training load in words.
- "16 exercises" counts exercises only; Plan doesn't say Rest twice.
- "No coffee after 2pm" everywhere; "4% over norm" so the Koach line fits.
- Darren's name on You (no more "night owl, Darren"), "17 Jan".
- "See an example" hidden once you have your own data; Export date label above the boxes.
- Recover hides "feel after" until logged; follow-along stretch count says some are done each side.

## 52. The small ones left from the review (6 Dec, pushed)
- Follow-along: tiny body figures gone; a tinted "Works: lower back, upper back" line instead.
- Charts: the last value sits above the end dot with a halo, not on top of it.
- Recover: "Learn: ice baths, sauna and more ›" is a tinted pill on one line.
- Coach dashboard: Appearance picks are blue with a tick.
- Still open: Progress cut down to charts and one-line summaries (own batch).

## 53. Plan: "See the session" button sits on top of the session text (6 Dec)
- Cause: the Week view pinned the button to the card corner, and the Day view fold shared a class name with the Today layout.
- Status: fixed and pushed 6 Dec (4daf7f2).

## 54. Premium redesign, all pages (6 Dec)
- Status: built and checked (journey walk and programme check: 0 fails; every + sheet button opens the right sheet). Pushed 6 Dec (4daf7f2). Open: email under your name on You is faint over the dark photo.

## 55. Redesign too tall and spaced out (6 Dec)
- Today cut off at Check in on the phone; too much space at the top of every page; Koach's read three pages long; Ask Koach kept old chats; body map's blue scanner look didn't fit.
- Status: fixed and pushed 6 Dec. Also covers the faint email on You.
- Added after review: Ask Koach clunky and slow (now talk first, quicker model, shorter answers); two Koach symbols on Today; gradient camera on Food; Food ring colours out of place and numbers too big.
## 59. Things sitting on top of each other (6 Dec, pushed 7 Dec)
- Plan: "See the session" sat on top of the session line on narrower phones (Darren's screenshot). Now on its own line under it.
- Recover > Routines: fix 50 made the routine cards 220px wide, so two cards ran off the screen. Fixed.
- New check: tools/qa/overlap_check.py opens every screen and every plan day, both looks, at 360/390/412 px, and fails on any overlap.
- Why it was missed: previews were at 390 px with sample text, and no check looked for overlaps. Previews now include 360 px.

## 56. Daily five "Change" button cut off on a 360 phone (7 Dec)
- Status: fixed and pushed 7 Dec (stars drop on narrow phones, Change stays whole).
## 60. From Darren's session, 7 Dec (pushed 7 Dec)
- Copenhagen plank: only 4 s to swap sides. Getting round to the other side takes 10 to 15 s. Check every exercise for enough time to swap sides, change position or move kit. No benefit rushing it.
- Plate picture (which plates on each side of the bar): take it out. Takes space and time.
- Set counter not noticeable enough when tired. Couldn't tell 1 of 3 from 1 of 2 (a set fewer than last week). Make it clearer, not in your face.
- Had to leave the step screen to see if the block had 2 or 3 exercises. Show the block's exercises on the step screen.
- Glitch: the warm-up got thrown into the middle of the session at some point. Find out why.
- Koach must act like a real coach in sessions: calf niggle logged on 3 days (2 to 3 out of 10), yet pogo hops were left in. Should have swapped or eased the pogo hops and said keep an eye on calf raises. Same after a run: give advice.
- Built: holds count you in (Copenhagen 10 s to get set, 15 s to swap; side plank 8/10; others 5/10), with "Start now" to go early. Follow-along floor stretches get 12 s to swap, standing ones 8. Plate picture gone. Big "Round 1 of 3" with bars, "One less than last time" when sets change, block's exercises as chips on the step screen. Warm-up only shows before the first set (it was showing at the top of All sets mid-session). Koach: a niggle on 2+ of the last 3 days (or 3+ today) swaps the exercises that load it and says why, with "Keep the session as planned"; run days get advice for the niggle; a logged run gets a one-line read. New check: tools/qa/session_rules.py.

## 61. Page review, 7 Dec (pushed 7 Dec; picked: Plan A, Patterns A, Body map A, Food B with A's banner, Meal plan B)
- Plan opens on Week; it should open on Day.
- Plan Day: the session card itself should be the button (no "See the session" fold). Too much text on the card. Is the green "Done" tag the right tick? The session description needs to be better. Snap board and Photos: maybe in the wrong place.
- "Big days" is wordy and forgotten at the bottom. Show the 16 weeks side by side, call it "Your plan" (personal), not described on the page: tap in to see it. Year plan, Edit plan and the 16-week swipe ("Week 4, Foundation") are fine but could look a lot better.
- "Your week could fit better": Koach should just suggest the change itself, at the top in the Koach message. "Training done for today" belongs up there too. Koach's message shouldn't be the same on every page.
- Month is okay.
- Progress is fine. Body map is fine but the figure is blocky: make it more AI, futuristic.
- Patterns is weak: "4 days, no niggles" takes 4 lines. Hard-hitting bullet points, far less scrolling. "What links up for you" is what people want to see: lead with it. Patterns are what Koach should feed back to you.
- Today, Food and Meal plan: "shocking". Lots of proposals wanted.

- Built and pushed: Plan opens on Day. Day: Koach's message on the photo for the day (niggle swaps, done read, rest), the session card is a photo card and the button (Start / Open, Log it folds the log form, Done shows the gradient tick with minutes and how it felt, Edit/Board/Photos/Exercises as small pills), Postpone/Move/Skip small under it, "Your plan" with 16 weeks as bars in the Keel gradient (tap a week to open it), the next big day under it. Week: Koach suggests the better week itself (Show me / Use this week), "Your plan" bars replace Big days and All 16 weeks (Every day opens the full grid). Patterns: Koach leads, number-first one-liners, week vs last on one row, niggle-free and best days as two tiles. Body map: glow and gradient outline. Food: one ring and three bars, water and plants chips, planned meals in the list with Ate it, Snap/Say/Type/Favourites bar, timeline and drinks/plants rows folded away. Meal plan: Koach line, Tonight card (How to make it, Ate it, Swap), Next 3 days, Next shop / Recipes / My food tiles. Koach messages use Today's on-the-photo style.
- 7 Dec pm: every page's Koach comment now matches Today's exactly (eyebrow "Koach · time", same size and place) and is kept as short; the Meal plan card uses a Keel gradient band with the meal's protein, carbs and fat instead of a landscape photo.

## Found by the new automatic checks (6 Dec, open)
- 7 Dec, after the redesign: on Today the Ask Koach button sits on top of the Koach line.
- New user: Checked in still shows the old long Morning check-in (Say it, Type it, 1 to 5 rows, bed and wake boxes) instead of the new sheet.
- Picks not blue: check-in day tabs (Today/Yesterday/Other day), meal tabs (Breakfast/Lunch), Progress range (6 wks), Body map filters, follow-along length (15 min), fasting window, Outside/Treadmill, "Tick it off".
- Weigh-in Save and "Drop it" are solid buttons, not style B.
- Recover: the temperature (80°C sauna, 38°C hot tub, 39°C bath, 11°C sea) is amber/blue on white, too faint in light.
- You: "Get fitter · Week 10 of 16 · ends 17 Jan" and "Join with a code from your coach" are cut off.
- Today > Koach: "How is this worked out?" sits on top of "Tonight".
- Mobility: a stretch's detail sheet has no close button.
- Large text (phone text size turned up): Progress sub-tabs and range pills run off the screen; day picker "Today 6 Dec ▾" cut off; Balance sheet "17%" on top of its label; Plan "Tomorrow · Monday" on top of "07:00"; Plan Koach note cut off; Recover Learn pill off the edge.

## 62. Keel Staff redesign: app look, sport photos, + Add, Just say it, Mark absent (7 Dec)
- Status: built, every screen checked in dark and light on phone and laptop, pushed 7 Dec. Just say it uses Koach on real squads (not testable in the demo); absences are saved as a restriction starting "Absent".

## 63. Batch from the 6 Dec app review (Darren agreed 7 Dec: option A)
- Status: PUSHED 7 Dec, Darren said push after seeing the previews.
- New check: tools/qa/logged_safe.py (nothing logged gets wiped or made up). Full set: no new fails against live; the open ones are older looks and large-text items.
1. Paint the hours opens blank on a day with typed or spoken hours, and Save wipes them.
2. + > Just say it opens Ask Koach, so nothing gets logged. Goes with no. 1.
3. Follow-along logs the full time when skipped through, and 1 minute when closed straight away.
4. Morning check-in opens with the night before last set, so Done logs the same sleep twice.
5. Niggle-free days only count pain of 3 or more.
6. Pop-up messages sit behind open sheets.
7. Balance sheet cut off after Body and won't scroll.
8. Export: Excel button white on white in light.
- After this: rerun the app review on the new design, then pick the looks and wording fixes from that.

## 64. Broken things from the 7 Dec app review, and one careful answer for niggles (Darren agreed 7 Dec)
- Status: PUSHED 8 Dec, after Darren saw the previews.
1. Done as planned saves on the tap. How hard is an optional slider after. With no rating, the planned effort counts towards load (planRpe), in the app and on Keel Staff. A failed save is never shown as done. No Log it on future days. The log form no longer folds away when you pick Done, Partial or Missed. The How did it go? pop-up doesn't follow a one-tap save.
2. Month has its colour bars back (the recipe card PDF bars had the same class mix-up).
3. Every day opens the 16-week grid, it stays open, and all seven days fit at 360.
4. Food: the top card stays on Vitamins and Supps; Food opens on Totals again after you leave it.
5. Patterns draws its cards once (Niggle-free was repeating for new users).
6. Niggles, lower back down, at 3+ today or 2+ on two of the last three days: no sprints or jumps, deadlift and split squat lighter, Threshold and Speed + long become an easy run. 5 or more: skip training, get it looked at, no Start button. Same words on Today, Plan, in the session and on Keel Staff. Eased sessions never trigger "too easy, step it up". Evan has been asked to look over the rule; answer not in yet.
- New check: tools/qa/batch64.py. Protein, carbs and fat rings are no longer flagged for not being in the gradient.
- Next: 66, the looks, flow and wording items from the same review. Check each against the latest code first.

## 65. Check-in and Log it, from Darren's screenshots (8 Dec)
- Status: PUSHED 8 Dec with 64, after Darren saw the previews.
1. Check-in: Today looks like is gone. The session question is gone; Koach gives a line instead (get it in, or well done if it's logged). Not training today is Skip on Plan, which also switches food targets to a rest day.
2. Sleep bar: same look, nothing added. Move fast to get close, slow down and it goes 5 minutes at a time. In bed (moon) on the left, Slept in the middle, Woke (sun) on the right; times are bigger and clear of the thumb; the one you're moving grows and the other fades. No jump when you grab a handle. Opening the check-in no longer rounds logged times.
3. Phone away: hours follow the bedtime as you change it. Time beside the label, blue fill.
4. Fell asleep is the same switch as Woke in the night: Straight away / Took a while.
5. Log it: one switch (As planned, Changed, Missed) and one main button. Mint button, scroll wheels and the half-way slider are gone. Skipping how hard no longer saves a made-up 6. A failed save is not shown as done.
6. Woke in the night buttons were dead: the 16 bars on Plan used the same hidden name (data-kqwk) and took the tap. Renamed. Nights since the Plan redesign may have no answer saved.
- New check: tools/qa/batch65.py

## 66. Looks, flow and wording from the 7 Dec app review, and the Today flicker (8 Dec)
- Status: PUSHED 8 Dec 2026, approved by Darren.
1. Today: the norm pill no longer flickers on opening (old layout painted first, wording changed a frame later).
2. Food: Log food sheet, fasting sheet, My food and meal-plan settings in the one style. Time bar instead of the phone's clock boxes.
3. Plan: plain words for RPE and shorthand, one Done in Edit plan, Add a session starts with nothing picked, the day card is the button.
4. Today, check-in, Progress, Recover, You: one bedtime everywhere, amber when under norm, + Niggle goes straight to a neutral body map, Mobility shows a small body map, Learn and Export go back to where you came from.
5. Keel Staff: one rule for Squad, S&C and the player page. 75 or more Ready, 55 to 74 Cap the effort, Modify for under 55, a niggle, unwell, restriction, rehab or a load spike over 150%, then Unavailable. Limited on Squad now equals Hold back on S&C (a load spike counts as Modify, it didn't before). Mindset count matches its page.
6. Keel Staff on a phone: ring centred, logo readable, tables fit (lifts drop Trend; food shows days, calories, protein), names wrap, filters fit, chart numbers bigger, body map like the app, Player review slides title readable in light.
- New check: tools/qa/batch66.py. Niggle rule (64, no. 6): answered 8 Dec, see 67.

## 67. Niggle rule settled, and how to mend it (8 Dec)
- Status: PUSHED 8 Dec 2026. Darren passed on that Evan said it was fine.
- Answers (Darren, 8 Dec, to the five questions drafted for Evan): ease at 3 and stop at 5 right; a 2 on two days is enough; hamstring, calf and groin stricter; 5 or more is not a full stop; swaps right, override allowed up to 4.
1. Hamstring, calf and groin ease from 2 on the first day, and stay eased until two clear days (how strict is George's pick).
2. 5 or more: rest that part, train the rest. Leg: upper body. Lower back: light supported upper body. Shoulder or neck: light legs. 30 minutes, no running. Get it looked at.
3. 8 or more, "Other", or sore top and bottom: no session until it's seen (George's pick).
4. Mend sheet per area: do, don't (no hard stretching), ready for more, get it seen. Opens after logging a niggle of 2+, from Plan and from Recover.
5. Mobility leaves out stretches on a sore part (it used to add them), in ready-made routines too. Koach no longer says to stretch a sore calf.
6. Today says what the day really is (it was saying "Easy run today, keep it steady" with a calf at 6). "4 of 5 logged" stays on one line.
7. Sets already logged don't change if a niggle is logged after. Keel Staff eases hamstring, calf and groin from 2 and says "train around it" at 5 to 7.
- New check: tools/qa/batch67.py.

## 68. Food log from Darren's screenshots (8 Dec evening)
- Status: PUSHED 8 Dec 2026, approved by Darren.
1. Snap bar sits above the meals already logged.
2. Say and Type were the same screen: now one Koach mic. Log bar is camera, mic, star, no words, on the Food page and in Log food. Every talk screen looks like Ask Koach: big Koach mic, "Or type it", gradient arrow. The arrow stops the mic, waits for the words and logs them. Closing the screen turns the mic off. Every other mic is a rectangle with the thin Keel edge (round ones looked too like the +).
3. Breakfast/Lunch/Dinner/Snack picker did nothing when Log food was opened from + (it saved the pick but never redrew). Fixed. The picked meal is now used when you say or type it, and doesn't stick for next time.
4. Wrong ring colours: fixed in 66, his phone was still on an older version. A tab left open now loads the new version by itself when you come back after a minute away, unless something is open or half done.
- New check: tools/qa/batch68.py.

## 69. Batch from the 8 Dec app review (Darren agreed 9 Dec)
- Status: agreed, not built. Previews of every screen in light and dark before any push. Check each item against the latest code first (review was on b432c2f).
- First: no. 1, then the rest of the broken ones, then the looks, flow and wording.
- Re-checked 15 Dec on p140 (sample data, 390 and 360, both looks). Still open: 1 (Edit/Exercises on a done session flip the card to Not started; Photos button gone), 2 (future Start starts straight away, saved under the future date), 3, 4, 5 (Edit plan at 327-407 px on a 360 phone), 6 (mic and Ask go to GPS). From 7: Start/Open solid black; Set time uses the phone clock box; part-done card says Done · 30 min; 16-week grid 35'/Thr/Spd/Str and old key; Sleep sheet "last coffee"; Balance sheet Morning pulse and Sick / run down; 5 min calming sighs says about 6 min; Food patterns headings jammed; dead strip under closed Progress sections; staff Add note solid, Squad trends says hover, staff tables scroll sideways. Sorted since: past/future day wording, Speed shorthand, coach note wording, Koach overview, loosen-out title, food i, box padding, Edit plan day size, Mindset tab, Niall status, deadlift start weight. Not checked (sample can't reach): meal plan settings and rounded eggs, staff Messages and Test result boxes, split squat buttons, All sets ticks, Nordic reps, get-ready choices.
- Old automatic-check items still open 15 Dec: picks not blue (check-in day tabs and day chips, meal tabs, Progress range, Body map filters, follow-along length, Export range); Other day cut off; large text date pill and Body map Custom; Recover temperatures 1.7:1 in light; Child's pose sheet no close; Drop it not style B; "Training done for today" faint on Checked in. Ask Koach overlap at 360 is a false alarm (boxes touch, text doesn't).
- 15 Dec, found while checking: the fix 114 Food safeguard pulled you back to Food (and could reload) if you tapped elsewhere within half a second. Fixed (cancels on any later tap or hash change), pushed 15 Dec with 115.
1. Finished session in Plan: Edit, Photos and Exercises open the form or the photo picker straight away. The card stays on Done; it never goes back to "Not started" or shows Start.
2. Future days: Start on a session for a later day asks "Doing it today?". Yes moves the session to today straight away, before the first set, so it is saved under today's date. If the app reloads or you get logged out mid-session, it picks up on today, not on the old date. No: nothing starts. (Fix 64 only blocked Log it.)
3. You: "Change answers and rebuild my plan" gets a Back arrow.
4. Body map, Custom: the weeks box goes on its own line under 6 mo and Custom.
5. Keel Staff, Physio tab: Edit plan and Move to stage 2 go under the text on a phone.
6. Keel Staff: "Ask Koach about the squad" and the mic on Squad open the Ask Koach sheet, not GPS.
7. All the looks, flow and wording items in the 8 Dec review (Plan, Step-by-step, Food, Today and Koach, Check-in, Recover, Progress, Keel Staff), with the review's fixes. Includes the four marked (again): Koach's overview label, box breathing and wind-down times on Start, the dead strip under closed sections, small chart labels.

## 70. Guided voice: OpenAI shuts off gpt-4o-mini-tts on 6 Jan 2027 (noted 9 Dec)
- Status: NOT BUILT. Must be live by Mon 4 Jan 2027 at the latest (shut-off is Wed 6 Jan). Banked with the next batch; preview and push as normal.
- Why: api/tts.js (Recover breathing and mobility follow-along, the "calm Irish voice") calls OpenAI /v1/audio/speech with model gpt-4o-mini-tts (TTS_MODEL env var, default gpt-4o-mini-tts). OpenAI email 8 Dec: tts-1, tts-1-hd and gpt-4o-mini-tts switch off 6 Jan 2027; recommended replacement is gpt-realtime-2.1-mini (Realtime API, not a drop-in on the same endpoint).
- If Azure keys (AZURE_SPEECH_KEY, AZURE_SPEECH_REGION) are set in Vercel, Azure (en-IE Emily/Connor) is already the main voice and OpenAI is only the fallback. If not, OpenAI is the only server voice and it will fail on 6 Jan (app then drops to the phone's own voice).
1. Check Vercel env: Azure keys set? TTS_MODEL set?
2. Make Azure Irish voices the main voice (code already there; free tier covers normal use). Set the keys if missing.
3. Move the OpenAI fallback off gpt-4o-mini-tts to gpt-realtime-2.1-mini (audio-out only), keep the Irish STYLE instructions and the marin/cedar voices if supported; drop TTS_MODEL default.
4. Clear the tts-v3 cache key (bump to tts-v4) so old clips aren't mixed with the new voice.
5. Test both voices (male/female) on a phone, both looks; check the fallback to the phone voice still works.
- Not affected: hold-to-talk transcription (api/transcribe.js uses gpt-transcribe).

## 71. Drinks sheet: Favourites, time bar, Other drinks (Darren's screenshot, 9 Dec)
- Status: PUSHED 9 Dec 2026, Darren said yes after seeing the previews.
1. One "Had it" time bar near the top (same bar as the rest of the app, 05:00 to now). It sets the time for whatever you log below; back to Now after each log. The up-and-down wheels are gone from the whole sheet.
2. Favourites: its own card, always open, grouped Coffee / Tea / Other drinks / Alcohol. Each one is a row with a short name ("Double cappuccino", "Medium · almond milk") and a +. One tap logs it at the Had it time. Star any drink in a Today list to add it.
3. Coffee and tea: tap the drink (blue pick with a tick), then Size and Sugar switches and Milk chips, then Log it (style B). Today list uses the short names.
4. New Other drinks section: cola, diet or zero cola, lemonade, other fizzy, orange and apple juice, milk, smoothie, sports drink, squash, kombucha, or Something else (Koach works it out from words or a photo). Sizes Glass 250, Can 330, Bottle 500, Pint 568 ml. Counts towards water, calories and caffeine. Named "Cola, 568 ml" (the word pint made it count as alcohol).
5. Alcohol: grouped Beer and cider / Wine / Spirits and more, tap to pick, then Log it. No "usual" row.
6. Sections open one at a time. Coffee header counts coffee and tea only.
7. Favourites layouts A (tabs and 2 across, first 6 then All), B (swipe rows), C (3 across) built to compare; Edit removes; drink favourites up to 40. Darren said A looks good (9 Dec); A is the default. Tabs size to their word so Breakfast fits.
8. Food favourites in the same style (meal tabs, 2 across, + adds straight to the meal you came from, tap the dish to change it first, Edit, New dish). Old list kept behind FVNEW until Darren picks.
- New check: tools/qa/batch69a.py. Quick full set: no new fails (old ones only: picks not blue elsewhere, large-text cut-offs).

## 72. Darren's own North West photos in the header rotation (9 Dec)
- Status: PUSHED 9 Dec 2026, Darren said yes after seeing Today in Keel and Keel light.
1. Three of Darren's own photos added to p3/img at 640x1136, toned slightly to match: glencar (Glencar Waterfall), gleniff (Gleniff Horseshoe road), schoolhouse (old schoolhouse under the Dartry cliffs).
2. All three join the daily Today rotation in both looks; Glencar is forced for Thu 10 Dec, the first day after the push.
3. Glencar source is a small landscape shot, so it is upscaled; swap for a portrait phone shot when Darren has one.

## 80. Calorie target back on the ring; supplements stay manageable (Darren, 12 Dec)
- Status: PUSHED 12 Dec 2026 (p112), Darren said yes after the previews.
1. Food ring: under the kcal number it now shows your target, "2,700 kcal" (no "of"), like the macro bars.
2. Supps (5 or more): the ones you've had in the last 14 days (or added in the last 14) sit up top, 2 across, most-used first, with the x1 stepper on ticked ones. The rest fold under "Not lately (N)", never deleted; tick one and it moves up next time. Edit or delete and Add stay as they were.

## 82. Supplement tiles tidied (Darren's screenshot, 12 Dec)
- Status: PUSHED (p114). Preview sent 12 Dec.
- Long names wrap to 2 lines instead of being cut ("Seven Seas Omega", "SiS Hydro Lemon and"); the small line is the dose only; "Mixed with 300 ml water" becomes a compact water drop with - 300 ml + under the x1 stepper, inside the tile (it ran off the edge).

- v2 (12 Dec): tiles show a tick, short name and dose; tap the tile to tick it. The i button opens a sheet with full name, dose, what one (or ×N) gives you, how many today, water, short name and take/undo. Status: PUSHED (p113).

## 81. Log what you actually did for a session you added beforehand (Darren, 12 Dec)
- Status: PUSHED 12 Dec 2026 (p112), Darren said yes after the previews.
- Also: a session added for a day now makes it a training day for food targets straight away (was only once logged). Rest day with Pulp Christmas Games added: 2,700 kcal, 100 g carbs -> 3,150 kcal, 150 g carbs, 180 g protein, 200 g fat.
- Added session on a rest day: "Log what you did" on the card. Added session on any other day: "Log it" on its Also today row. Both open the Did something else today form on that day, set to A class for classes, with "Hyrox class at 07:00: " typed in so you just add what you did (or photo the whiteboard). Once logged, the card reads "Rest day planned, you did X instead."

## 79. A session added on a rest day takes the rest card's place (Darren, 12 Dec)
- Status: PUSHED 12 Dec 2026 (p111), Darren said yes after the previews.
1. Plan Day: rest day with a session added for today: the rest card keeps its photo and colour but reads "Class" with "Pulp Christmas Games · 07:00" under it, and "Instead of your rest day. Keep the rest" (Keep the rest takes the added session off). The Also today card no longer repeats it; only Add another session stays.
2. Once it's logged: the card moves to the top under Koach and reads "Rest day planned, you did Pulp Christmas Games instead." Koach says the same.

## 78. Koach reads the whole day before it speaks; Session tile goes to the session (Darren, 12 Dec)
- Status: PUSHED 12 Dec 2026 (p111), Darren said yes after the previews.
1. One set of rules (kqDayRead) for the Today and Plan headlines, checked in order: injury that says stop > already trained today (planned or added) > skipped > a session you added for today ("Also today") > rest day after 2+ days without training ("Time to get moving", fit something in) > the planned session by your balance. Then it adds a short night (<6.5 h) and yesterday's food if it came in light (kcal or protein under 70% of target).
2. Days without training are counted from logged sessions and logged extras, so three rest days in a row never gets "Rest day" a fourth time without a push.
3. Today's Session tile now goes to today's session on Plan (Day), where the session, Also today and Add another session are. The + bar's Session still opens Log a session.
4. Food's back bar and Koach can no longer be left behind on Today (Darren saw "‹ Food" and two Koach messages after tapping Session).

## 77. Load-up on the Leitrim pitch at dusk, word centred (Darren, 10 Dec)
- Status: PUSHED 10 Dec 2026 (p110), Darren said yes after the preview video.
- Background is the misty Leitrim pitch at dusk from Darren's "The season starts in the dark" image (p3/img/pitchdusk.jpg, cropped clear of its text), faded a bit; the word sits in the sky above the posts. The word is centred on its letters (the swoosh made it sit about 15 px right of centre); it still flies into the header logo.

## 76. Drink times, before and after logging (Darren, 10 Dec)
- Status: PUSHED 10 Dec 2026 (p109), Darren said yes after the preview.
1. Food page Drinks card: "Had it  [clock] Now" pill above the favourites. Tap it, pick the time on the time bar, Save; the next favourite you tap goes in at that time, then it goes back to Now. "Now" link resets it.
2. Every drink in a list (Food card and Drinks sheet) shows its time as the same clock pill as food. Tap it to change the time with the time bar; meal follows the new time.
3. Drinks sheet keeps its own Had it bar for the pickers.

## 75. Load-up smoother, skipped card tidy (Darren, 9 Dec late)
- Status: PUSHED 9 Dec 2026 (p108), Darren said yes after the previews.
1. Load-up no longer clunky: a blurred copy of Fowley's Falls is in the page so the screen is never blank, the sharp photo fades over it once loaded (and is preloaded), the screen clears as soon as Today is drawn (not 0.9 s later), and the keel word flies into the header logo instead of vanishing. Header logo hidden until it lands, so there are never two.
2. Plan card: when skipped, just the yellow Skipped flag top right (it covered "Hyrox" before); no status row. Tap the flag to put it back on the plan.
3. Koach on a skipped day says only the day-off line; the niggle note ("no sprints or jumps in class") no longer shows under "Day off training."

## 74. Drinks like Food, drinks on the Food page, skipped sessions show on the Day card (Darren, 9 Dec evening)
- Status: PUSHED 9 Dec 2026 (p107), Darren said yes after the previews. (Built as "72"; renumbered 74 because the North West photos took 72 in another session.)
1. Drinks sheet laid out like Food: a summary card (Water L, Caffeine mg with last time, Alcohol std and this week), water buttons, the Had it time bar, Favourites (2 across, tabs), then three buttons: Coffee or tea, Other drink, Alcohol. Each opens its own page with Back; Log it brings you straight back.
2. After any drink is logged: a green "Added Cola · Pint · 568 ml at 21:39 · Undo" strip at the top, and that row lit up in the Today list (all drinks in time order, with star and x).
3. Food page: the Drinks card now has your top 4 drink favourites (one tap adds, same Added strip with Undo) and "Something else" that opens the Drinks sheet. Today's drinks fold under it.
4. Plan Day card: a skipped session gets an amber Skipped flag on the photo, a faded photo and "Skipped · you chose not to do it · Undo". Undo puts it back on the plan.
5. Hyrox class: the line under the title no longer repeats it ("Your fixed morning class"); it says "Hard session, 7 to 9 out of 10 · 45 to 60 min".
6. Plan: Koach's headline no longer repeats the session name ("Hyrox class today."); it gives the advice ("Do your Hyrox class, but ease off a notch.") or "Day off training." when skipped.
7. Food: drinks no longer make their own Snack card; meal cards leave drinks out (water and shakes stay) and the Drinks card holds them, with its kcal in the header.
8. Food log bar stays camera, mic, star (Darren: leave it as it was; drinks button tried and dropped).
9. Food totals card: Fasted, water (opens Drinks), plants and high/low pills in one line at the top beside the i; under the bars only What to eat and the tabs.
10. Food: the Drinks card sits above the meals (never below food), compact: favourites in one sideways row with Something else at the end, today's drinks folded.
10b. High and low: each its own pill ("1 high", "3 low"); when both, one split pill with a warning 1 and a down-arrow 3 so the line still fits at 360.
10c. All top pills the same height and size (high was bigger). Top line order: water first (sky blue, opens Drinks), then fasted hours in yellow with no word (tap opens as before), plants, high/low (both words fit now).
11. Drinks sheet: alcohol reads 0/17 this week on one line.
- Checks: batch69a.py updated (Added strip, row lit up, back to Drinks after Log it). Quick full set: no new fails once the Food card's small line was shortened.

## 73. Keel load-up screen (Darren, 9 Dec)
- Status: PUSHED 9 Dec 2026 (p107), Darren said yes after the preview video.
- Full-screen Fowley's Falls photo (more of its green showing, 9 Dec) fades in behind, the keel word rises out of a blur, the gradient line draws round it, a thin gradient bar slides while loading, then it all lifts away into the app (at least 1.6 s so the line finishes). Sign-in skips it straight away. Light look has a pale version. Reduced-motion users get no animation.

## Quality check (4 Dec)
- tools/qa/programme_check.cjs: every plan session checked for step-by-step sense (pairs, each-side holds, bodyweight, readable doses). Flags for Darren: uneven pairs in the plan (Foundation B1 3 v B2 2; Build and Specific A1 4 v A2 3), "12 each" wording on calf raises.
- tools/qa/journey_walk.py: runs a whole strength session on a phone screen, checks it reaches the finish with no errors, and counts taps (budget: 2 to start, 2 per set).

## 83. Plan's Koach showing on Today, long headline (12 Dec)
- Pressing Plan from Today could leave the Plan page's Koach message stuck on top of Today, so two Koach blocks showed.
- Fix: Plan's Koach never goes onto Today, and Today clears any that slip through on a slow phone.
- Headline used the whole logged text ("Pulp Christmas Games: 90 min ... wall ba done."). Now it uses the session name: "Pulp Christmas Games done."
- Once you've trained, no "short night, keep the effort down". After 5pm, no "get protein in at every meal today".
- Status: PUSHED (p114).

## 84. Nutrient tanks and "Worth taking" (12 Dec)
- Each nutrient is judged over how long the body holds it. Daily: water, protein, fibre, salts, vitamin C, B vitamins. 7 days: omega-3, iron, zinc, folate, vitamin A, selenium, iodine. 4 weeks: vitamin D, B12. The vitamins list tags these "7-day avg" or "4-week avg" and colours them on that average, and the "topping up" gaps use it too.
- Supplements get a "Worth taking" card built from 4 weeks of food. Vitamin D is advised Halloween to St Patrick's Day unless you take one. Omega-3 counts fish days this week. Others are flagged when food averages under 70% and nothing you take covers them. A "Covered" fold lists what's sorted.
- Tap one: why it matters, your numbers, fish days, what you take, how long it lasts in you, food first, safe dose, GP note.
- Status: PUSHED (p114).

## 85. Supplements tidy, Not lately, camera, short Today Koach (12 Dec)
- The four pills under supplements become one slim row: Add, Edit, Labels. "Which ones are worth it?" goes; Worth taking replaces it.
- Not lately was opening empty (its tiles were wiped before being moved). Fixed, and it stays open after a redraw.
- Adding: placeholder only ("Name and dose, e.g. creatine 5 g"), Camera button (opens the camera) and Photo button. After adding, its details sheet opens so you can check what was read. Toast is just "Added X".
- Header line now "Tap to tick. Tap i for details."
- Worth taking only counts supplements you've taken in the last 2 weeks; one you have but aren't taking is flagged as such.
- Today's Koach: headline is the day's read ("Pulp Christmas Games done."), greeting moves to the small top line, body is 1 to 2 short sentences, and text runs the full width (only the top lines leave room for the mic).
- Status: PUSHED (p114).

## 86. Drinks fold into a slim bar on Food (12 Dec)
- Drinks card stays above the meals but closed by default: one line with the cup, "Drinks", a water bar, "3.2/3 L" and how many drinks. Tap for the full card (Had it, favourites, today's drinks). It opens itself after you add one so Undo shows.
- Status: PUSHED (p114).

## 87. Build, Ready and Week on Today (12 Dec)
- The big ring becomes Build: starts at 0, fills as you bank the day's points, never drops. Points depend on the day. Training: check-in 5, session 30, protein 20, meals logged 10, water 10, recovery 10, bed on time 15. Rest: check-in 5, easy movement 15, recovery 15, protein 20, meals 10, water 10, bed 25. Niggle: rehab 25, kept off it 10, bed 20, plus food and water. Extra training never adds more.
- Bed on time is your usual wake minus 8 h 15, checked from the next morning's check-in.
- v2 (12 Dec, his pick C): the ring is a rising tide. Water in the Keel colours fills the circle as the day's points are banked (gently moving), the number turns white where the water covers it. Outer ring in Keel colours is Body (this morning's old Balance score). Labels for now: TODAY and Body. No pills under it; week figure is off Today for now.
- Status: PUSHED (p115). Preview only.
- v4 (13 Dec): names decided. Water in the middle = Keel (how well you've looked after yourself today; fills as you train, eat, drink, recover, bed on time). Outer gauge = Charge (how much your body has this morning, from sleep and check-in), number sits in the gap at the bottom. No bead, no key. Ring thicker. Dashed line shows where you'd normally be by now. Still to build: rise animation when points bank, full-screen tap view with bubbles. PUSHED (p115).

## 88. Today fills the screen (13 Dec)
- Photo runs the full height of Today and fades late; light mode wash mostly removed so the photo shows. Keel circle bigger, page spaced to fill the screen. Darker small labels in light mode. Status: PUSHED (p115).

## 89. Calmer Keel row and tiles (13 Dec)
- Keel row: done = solid white (dark) / solid black (light) disc with the icon, not done = faint ring with dimmed icon, part done = thin grey arc. No gradient, no ticks; the Koach mic and + stay the only gradient buttons.
- Protein icon is now a steak, water a glass, so they don't look alike.
- Sleep, Food, Drinks tiles: a gentle light-blue waterline sitting under the numbers, filling to the level. The only colour is the dot by the name. Status: PUSHED (p115).

## 90. Check-in sheet stuck over the Plan page (13 Dec)
- After saving a check-in the sheet stays open as "Edit check-in". Tapping Session changed the page underneath but the sheet sat on top, so it looked stuck. Now any open sheet closes when you move page, and the tiles close it before they go. Status: PUSHED (p115).
- 87 icon taps wired (13 Dec): Check opens check-in, Session/Move go to today's session, Protein/Meals go to Food, Water opens Drinks, Recover/Rest go to Recover, Bed shows tonight's target time. Still to come: full-screen Keel view, rising water animation.

## 91. Keel icons too close together (13 Dec)
- The row now spans the full width with even gaps, icons a touch bigger (40 px), and each icon's whole column is the tap target. Status: PUSHED (p116).

## 92. Vitamins: drop the Today / Last 7 days switch (13 Dec)
- Each nutrient is already judged over its own window (today, 7 days or 4 weeks, fix 84), so the switch is gone. One line under the heading says so. Status: PUSHED (p117).

## 93. Batch from the 11 Dec app review (Darren agreed 13 Dec: all 24 fixed)
- Status: PUSHED 13 Dec 2026 (p118), Darren said yes after the light and dark previews. Already sorted before this batch: 5 (Recover tile gone, Keel row), 16 (period tags from fix 84/92). All checks run against p117: no new failures. Waiting for Darren's yes.
- Order: the two flow items first (15, 20), then the numbers that disagree (1, 2, 6, 16), then the rest.
Today and Koach
1. Last night's sleep: one figure and one verdict everywhere (Koach, Sleep card, check-in, Koach's read).
2. What 7 hours of sleep is worth: one figure from the same sum on Koach's read and Patterns, in Keel/Charge terms now Balance is gone.
3. Sleep sheet: last night's hours as the big violet number; sleep debt once; tonight note cut to two lines, one Tonight heading.
4. Koach's line differs on each page (Plan, Checked in, Koach's read), each about that page.
5. Recover gets a status like the others ("Not yet" or minutes logged), wherever that row now lives (Keel row).
6. Yesterday row shows every kind of day, Family included, and the same hours on paint, Yesterday and Checked in.
7. Paint the hours (dark): same text contrast on every painted hour (Desk Easy and Farm Light are too dim).
Plan and session
8. Week view Koach: "Sunday's sprints and long run", no shorthand.
9. Session overview: 12px gap, Start straight under the title.
10. Step screen: shorter name for long exercises (e.g. "RFE split squat"), B1/B2 chips on one line, Back and All sets stay on a 390 screen.
11. Timed holds: "Mark done" is a small tinted pill with ›, not a text link.
12. Superset rest: same wording on the overview and the step.
Recover
13. Moving stretches (Cat-cow etc.): "Move with your breath", not "Hold and breathe".
14. Mobility "This week" runs Monday to Sunday, same as Plan.
Food
15. Flow: log bar (camera, mic, star), Drinks, meals and plants pill stay under every tab, Vitamins and Supps included.
16. Vitamin D, Iodine etc.: say the period beside each figure everywhere.
17. Meal plan empty state: one line, "Plan the next 3 days".
18. Caffeine moves out of vitamins and minerals into Drinks.
Progress
19. 1 to 5 charts: whole numbers, every step shown (3 included); Training strain without decimals.
20. Flow: Sleep & recovery charts How you feel (the five faces), not the old Energy, Mood, Stress, Soreness.
21. Training this week and screens-off ticks: Session blue, not amber or orange.
Koach chat
22. Rectangle mic with thin Keel edge, plain send, message box sits above the bottom bar when it opens.
Keel Staff
23. Calendar event colours off green, red and amber (Training, Match, Meeting).
24. Backroom menu: Testing gets its own icon (e.g. stopwatch), not S&C's pulse.
25. (Darren, 13 Dec, from his screenshot) Sleep, Food and Drinks tiles: the water sits at the real level up the whole tile. Food and Drinks use their %. Sleep: full means no sleep debt this week; the gap at the top is the week's debt against one night's need (8 h need, 1.5 h debt = 81% full), with a small "1.5 h debt" line.
26. (Darren, 13 Dec) Sleep sheet: when there's sleep debt, a short note that one long lie-in won't clear it; a few steady nights at your usual times do (backed by the 2019 Current Biology weekend-recovery study).

## 94. Keel sheet: today's names and a lean tick list (Darren, 13 Dec)
- Tapping the Keel circle: heading "Keel 74" (was "Build"), "Training day · 26 still to bank". Bottom tiles say Charge (was Ready) and Week ("Keel 70, Charge 57"). Footer "Keel only goes up".
- The list matches the Keel row: solid disc with the icon when done, faint ring when not, thin arc when part done. No green ticks. Hint only on what's left. Tapping a row goes to that job.
- Status: PUSHED 13 Dec 2026 (p119), Darren said yes after the preview.

## 95. Darren's notes, 13 Dec evening (proposal stage, nothing built)
- Session already logged (Today > Session): drop Photos (no photos in a session). Cut the tiles to 2. Adjusted gets a corner flag like Skipped, own colour; tap shows what it was adjusted from.
- Plan: Day, Week, Month need to flow. Week all on one screen, no scroll. Maybe drop the Month tab and call the "Every day" link under the bar chart "Month" instead. Proposal first.
- Patterns "your week": too many pale menus, reads like coach talk; Koach should monitor and propose changes, not sit there permanently. Koach advice needs deeper logic than "hard day, ease the next".
- Niggle memory: Koach should know the calf niggle has been on and off for weeks and say so like a real coach: prompt the rehab on rest days, suggest trying something else if it drags on.
- Progress: Load section starts closed. Drop the heart-rate lying/standing detail from the front; manual and not always taken, consider replacing it until a wearable.
- Food: too much space above where you log; check against other pages (measured 13 Dec: log bar about 590 px down at 390x844, Plan's first card about 120 px). Drinks to the bottom, below the meals.
- Food tabs: Food in the top menu, then Log and Plan underneath.
- Meal plan: main jobs are get suggestions or tell it what food you have (photo or dictation). Clean flow: no stacking onto old lists, clear what's selected, no drop-downs that don't match the app. Ask 1 or 2 light questions (e.g. eating out for lunch?), allow real life, not everyone cooks every meal.
- What to eat: make the two choices clear up front, both for the rest of today: (1) tell Koach what you plan to eat and he works out the macros, (2) Koach tells you what to make from the food you have to hit the rest of today's targets.
- Food part PUSHED 13 Dec 2026 (p120): tabs Log | Plan under Food; the second day picker (Yesterday/Today row) hidden, the header date does it; log bar and meals straight under the top card (log bar about 550 px down, was 710); Drinks under the meals; What to eat opens on two choices for the rest of today (Tell me what to make / I know what I'm having). Checks: nothing new against p119. Meal plan flow next.
- Meal plan part PUSHED 13 Dec 2026 (p120): 2-step flow. 1) Got your food in? Yes: snap (up to 4 photos) or say it into a FRESH list (or reuse the last list), chips with ×, Next saves it as your food. Not yet: plan with a shopping list. 2) Where are you eating these 3 days (All at home / A mix / Mostly out) plus optional note; meals out get targets and options, not recipes. Plan view: New plan and settings pills under Next 3 days; the Settings drop-down is now a sheet. Checks: nothing new against p119.
- Plan and Progress part PUSHED 13 Dec 2026 (p121): Day: logged session has Edit and Exercises only (Photos gone), the time sits on the Done line, "+ Add a session" is a link in the card (the Add card is gone unless open or holding extras); adjusted sessions get a violet Adjusted (or Moved) flag, tap shows what it was and Put it back. Week: a one-screen week card (one row a day, ‹ ›, tap a day to open it, Edit plan link); the swipe strip only shows in edit mode; Every day link gone, Month tab is the month. Progress: Load starts closed; heart-rate card off the top (chart stays in Sleep & recovery). Checks: nothing new against p119.
- Patterns leaner, Koach proposals, deeper logic and niggle memory: done in 96 and 97 (p122).
- Month PUSHED 13 Dec 2026 (p121): one screen like Week, tap a day to open it in Day, no preview card or Add button, violet dot on adjusted days, Koach line ("December: 9 of 9 done so far"). Session colours changed app-wide off green and amber: Strength pink, Easy sky, Class blue, Threshold white (black in light), Long clay, Own muted. Checks: nothing new.

## 96. Koach that reads 4 weeks, remembers niggles and proposes changes (Darren, 13 Dec)
- Niggle memory: a flare is a run of days with an area logged, broken by 3+ clear days, over the last 28 days. 1st flare on a rest day: do the rehab today. 2nd: "Second calf flare this month", rehab daily, and proposes easing the next hard run. 3+: says it's a pattern, physio check, and proposes easy runs only for 2 weeks (threshold and long runs; strength and classes stay). Clear for 2 weeks after 2+ flares: back to full.
- Proposals: a "Koach suggests a change ›" pill on Koach's card (Today and Plan). Tap: the change, the reason, Make the change / Keep the plan. Making it writes a normal plan adjustment (src koach, shows the Adjusted flag, undo from the day). Keep the plan hides that one. Triggers: niggle flares; two hard days plus under 6.5 h sleep; 6+ hard farm hours yesterday before a hard day; a match or big day tomorrow.
- Patterns: Koach line is the action (e.g. "In bed by 22:30 tonight gets you the 7 hours"), the card has the number; Your best days and How balance is worked out move behind the i.
- Status: PUSHED 13 Dec 2026 (p122) with 97.

## 97. Injuries and run-up patterns (Darren, 13 Dec) — replaces the 3-clear-days flare count in 96
- An injury is one record (area, side, kind: pulled/tight/torn, ache or pain, joint, knock). Each time it comes back is an episode, however far apart. Episodes are niggle days broken by 7+ clear days.
- When a new episode starts, Koach's card shows "Koach has a question about your left calf ›": same injury as before (lists past ones with dates), or something different (pick the kind), or not sure.
- Run-ups: the 14 days before each episode against the 8 weeks before that: sleep, protein days, training load (strain), farm hours, recovery work, check-in feel. A factor shows when it was off in at least 2 run-ups and at least 60% of them.
- Four levels, most specific first: this injury; this area (any hamstring); this kind (all muscle strains anywhere; all aches, pains and joints anywhere, e.g. back, groin, hip, neck); whole body bar knocks. Knocks stay in the history but out of run-ups.
- Koach on Today and Plan: "Your left calf strain is back: 4th time since Jun 2025. Same run-up as before: sleep short, protein low. Time for a physio." Suggestions: back again eases the next hard run; 3rd time+ easy runs only for 2 weeks; early warning when the last 2 weeks match a pattern (2+ factors).
- Patterns: Injuries card (each injury, times, last). Injury page: timeline, what came before it at the best level plus a wider level, with "last time" figures; under 3 run-ups it says "possible links". "+ Old injury": area, side, kind, month and year as chips.
- Status: PUSHED 13 Dec 2026 (p122).

## 98. What's left of the 12 Dec review, plus Balance to Charge (Darren agreed 13 Dec evening: fix all)
- Rechecked against p122 first: Supps pills, My food arrows, fibre decimals and the green load pill were already sorted; large-text Food pills pass.
1. Class card (class instead of a rest day): after its time, Koach asks "Did you get to it?" (and never "Rest ."); the time on the line under the name; medium Log what you did; rest-day card hidden; one add link only.
2. Your plan lights the week of the day you're looking at.
3. Food: Koach doesn't say "keep the water going" once water's done (flags low carbs on a training day instead); calories with a comma (2,812); Drinks +250/+500/+750 wrap on big text.
4. Session: C1 badge not repeated; "Walk back to recover"; "Next: Accelerations, set 2 of 6".
5. Your goals: tinted Change pills with ›, days as Mon, Tue.
6. Weigh in: a small trend chart, one line of words.
7. Keel Staff: three Squad filters, sort in a small menu; player page Back top left, name once; four day labels only (no "Not training").
8. Balance and Ready renamed to Charge everywhere.
- Status: PUSHED 13 Dec 2026 (p123, staff c9r).

## 99. Batch from the 13 Dec app review (Darren agreed 14 Dec: all 21, plus the 9 still open)
- Status: PUSHED 14 Dec 2026 (p124, staff c9s/s5) after Darren saw the previews and said yes. Previews in both looks sent to Darren: https://claude.ai/artifact/DSHxZop31EdiLurGeEPjTK . Extras found while previewing: a lift eased for a niggle starts at about 80% of last time; kinds with 0 h left off Checked in; shorter calories title. Checks: all pass bar known items (Ask mic at 360 light, picks not blue, large text, faint Recover temperatures, batch67 'Today says the same' was failing before this batch). Not done: player's '1 / 18' step count on Made for today (routine itself now fixed for the day).
- Order: the numbers that disagree first, then the rest. Previews in light and dark before any push.
1. Session: every lift starts at the last weight lifted (Plan log or session), else the planned load, never 0 kg (trap-bar deadlift, calf raise holding a dumbbell). Add a check to the journey walk that fails if a lift done before starts at 0.
2. Bedtime (Darren confirmed 14 Dec): one sum (p3GBed, usual wake time less sleep need) used by the Keel sheet, Sleep sheet, Koach's read and Patterns. The Keel row's "Bed on time" uses the same figure.
3. Week tile: one weekly Charge figure, same as Progress and Patterns. The big number (the week's blend, 66) is dropped (Darren confirmed 14 Dec).
4. Family hours (and every kind): read from the painted blocks everywhere (paint, Yesterday row, Checked in).
5. Food Koach: "covered" only at target, else "11 g protein to go".
6. Today: fill the empty photo strip above the bottom bar (fix 88 intent).
7. Koach's read: plain words, no "Worth 15%" or "Worth 8%".
8. Checked in: good news in a neutral card with a small Keel tick, not amber.
9. My food add bar: camera, mic, third button, same as the Food log bar.
10. Match day calories: see 100 (event fuelling); until then fix the sentence.
11. Plan Day Koach: a line about the plan (what's next), not Today's line.
12. Recover "Already did something?": neutral tiles, colour only as a thin line (fold into the Recover rework in 100).
13. Progress: Food's macro colours on Days on target; Sleep timing bars violet, darker for better nights.
14. Patterns Injuries card lists logged niggles (lower back 3 Dec).
15. Body map muscle card back to "Balance: push, pull, front, back" (Darren 14 Dec).
16. Overview > Patterns compares How you feel, not Energy and Sleep quality.
17. Calories chart: "target tick", short title, detail behind the i.
18. Export: 30 days picked by default.
19. Move your plan: "Next Monday", or drop it when tomorrow is Monday.
20. Keel Staff injury status (Darren 14 Dec): an injury is never a full stop. A 5/10 is Modify, not Unavailable: no running, other recovery, strength or bike instead. Where the player is in it matters: a new or inflamed injury stays off running; in a rehab phase and improving, a return-to-run step can be offered. Niall Dolan (calf 3) also Modify.
21. Still open from earlier reviews, rolled in: Koach 6 v Squad 5 count; player page tabs off the edge; "Planned." with nothing under it; Made for today changes each open; "teal" in Activity line; Koach's read extra links; Checked in still lists Energy, Mood, Stress, Soreness; two back arrows on My food; "3150 kcal" and "2700" without commas.

## 100. Darren's notes, 14 Dec morning (proposal stage, nothing built)
- Order agreed 14 Dec: build 99 first, then the glitches and the sleep check-in (previews in light and dark), then event fuelling, meal plan and shopping PDF, Recover, mobility loop as separate batches.
Glitches (fix in the next batch):
- Food: Next shop and Recipes buttons glitch; My food opens an old Meal plan page that shouldn't exist.
- Progress keeps jumping to a Learn topic when tapped.
- Big + sheet: Check in, Weigh in, Feeling unwell aren't centred.
Proposals for Darren:
- + sheet: Check in, Weigh in, Feeling unwell as proper tiles (the Keel row circles under the number aren't obvious as buttons), so + is the go-to place.
- Sleep check-in: Woke in the night No / Once / A few times; if woken, "Awake for about" and "What kept you up" tags (mind racing, work, ate late, kids, animals or calving, toilet, too hot, pain, caffeine, alcohol, don't know). Slept = in bed less time awake. Late meal, caffeine and alcohol filled from the logs where we have them. Patterns link causes to sleep. Band fills awake time later.
- Event fuelling: any event with a time (match, 5K, 10K, Hyrox) gets a fuelling timeline: day before, pre-event meal, small top-up, after. Early events (soon after waking) move the main pre-meal to the night before. Applies to ordinary sessions too: Koach and the meal plan follow the session time (Darren trains first thing, so lunch never fuels his session; code: meal plan note hard-codes lunch / pre-training).
- Food Koach before the first meal: no "175 g still to go" at 6 am; a first-meal line instead.
- Meal plan: on Log, a compressed one-line-per-day menu, tap to open and edit; Plan view labels Breakfast, Lunch, Dinner, Snack clearly; 3, 5 or 7 days; shopping list for the whole span as a Keel-branded PDF to share (WhatsApp). "Train 6:30 · fast 12 h" pill reworded or dropped.
- Recipes: DECIDED 14 Dec, our own Keel library (no paid API). Must look good visually from day one: proper photo per recipe, macros pre-filled, cook it then add it to a meal in one tap.
  - Look agreed 14 Dec (mockup in chat): list with For you / All / Saved, photo, name, meal and time, macro dots; recipe page with photo header, four rings, ingredients per person, steps folded, main button.
  - Calories ring in the Keel gradient (as on Food), protein, carbs, fat in their own colours.
  - Koach line only when it earns its place: the recipe covers most of what's left of a target, fills a gap (e.g. low carbs on a training day), or would push you over (say so). Otherwise no line. Never shown before the first meal as "still to go".
  - Main button is the app's style B (gradient edge, soft glow). Label follows the next meal not yet logged by time of day ("Add to dinner"), tap to pick another meal.
  - Photos: one moody look, real food in steel, glass or ceramic, no plastic. Runway out of credits 14 Dec; Darren's own photos or ChatGPT images in the meantime.
- Recover: Learn as an icon up top; better flow; more sessions on every tab (more breathing types, mindfulness, Pilates incl. a calm bedtime Pilates, static stretching, movement); intensity tag so tough yoga isn't offered just before bed.
- Mobility loop: classes and follow-alongs (yoga, Pilates) count on the Body map by area; Koach builds a tailored 10 to 20 min session from the areas missed over 1 to 2 weeks, rotating so everything is covered.

## 101. Darren's 14 Dec notes, points 1 to 4 (from 100)
- Status: PUSHED 14 Dec (p127, with 102). Previews in both looks: https://claude.ai/artifact/WkQMpk3DWnyQ94uDx8YbAz
1. Glitches: Progress tab always opens Progress (it stuck on a Learn topic after Recover's Learn link). Meal plan's old Recipes and Next shop buttons hidden until the recipe library and shopping PDF replace them. My food route sorted in 99 (one back arrow, to Meal plan).
2. + sheet: Check in, Weigh in, Feeling unwell are tiles under the six.
3. Sleep check-in: Woke No/Once/More; if woken, the check-in gains ONE row, What happened (Darren 14 Dec: keep the check-in clean). It opens its own screen: say it (Koach fills it in) or tap Woke by (one pick), Kept awake by (one pick, incl. Nothing), Awake for (15, 30, 60, 120 min). All optional. Late food, coffee and drink are never asked; Koach reads them from the log. Slept = in bed less awake. Woke and fell-asleep answers now saved (they weren't). Patterns: What wakes you card (8 weeks) with Koach's line when late food or late coffee came before most broken nights.
4. Food: meal plan Koach doesn't count protein to go before the first meal, or when the rest of today's plan covers it; training-day note follows the session time (early session: last night's dinner fuels it, breakfast refuels); settings pill reads "Training at 07:00 · 14 h overnight fast".
- Checks: all pass bar the known list.

## 102. Meal plan menu, labels, 3/5/7 days, shopping list PDF (Darren's 14 Dec notes, point 5)
- Status: PUSHED 14 Dec (p127, with 101).
- Log: today's planned meals in one compact "Today's menu" inside the meals card: label and time, name on one line, Ate it; tap a meal to open macros, How to make it and Swap.
- Plan: Next N days lists each meal on its own line under its label (Breakfast, Lunch, Before training, Snack, Dinner).
- Plan length: 3, 5 or 7 days (switch under New plan; most people shop once a week). Shopping list cap raised to 80.
- Shopping list: plain rows grouped by where they are in the shop (fruit and veg, meat and fish, dairy and eggs, bread and grains, cupboard), tick to strike off. "Share the list as a PDF": Keel-branded A4, grouped, tick boxes, dates; opens the phone's share sheet (WhatsApp etc.), downloads on a computer.
- Old Recipes and Next shop buttons stay off (101) until the recipe library (103).
- Preview: https://claude.ai/artifact/QK7iuW94d6CvVJmQsx4uhx . Checks: all pass bar the known list.
- Found while previewing, for 103: the meal planner can pick a saved drink favourite as a meal ("Lunch: 2 cappuccinos and 2 teas"). The recipe library replaces that pool.

### Fix 102, round 2 (14 Dec, after Darren's review) — PUSHED 14 Dec (p127, with 101)
- Today Food tile counts food only (calories, protein, carbs, fat averaged); coffee alone = 0%, "Nothing yet".
- What to eat: main macros as rings (calories Keel gradient; protein pink, net carbs green, fat blue), vitamins as bars below.
- Log: meal plan folds into a "Meal plan" bar like Drinks (logged/planned count), above logged food, closed by default. Rows: icon, meal, time, Ate it. Tap for macros and How to make it.
- Swap removed everywhere (and from Koach's line). If you eat something else, log it.
- Plan: meal icons instead of slot labels, one-line key. Tools card moved above the days; "a guide, not a rule" dropped; training/fast pill renamed Meal times; My food is a pill beside New plan (the lone tile at the bottom is gone).

## 103. Keel recipe library (Darren's 14 Dec notes, recipes)
- Status: PUSHED 14 Dec (p130, with 104). Preview: https://claude.ai/artifact/B5F7WqrFVmC6sNknPN5Am8
- p3/recipes.js: 23 Keel recipes from the meal guide (LIB), same macros, ingredients for one, 1 to 4 steps each. Photos for omelette, chicken bowl, salmon; the rest get a Keel colour block with the meal icon until photos come.
- Recipes button on Plan beside My food. List: For you (6 picks for the next meal, by day type and protein left), All, Saved (heart).
- Recipe page: photo, four rings (calories in the Keel gradient, what it adds to today), ingredients, steps folded, style B button "Add to <meal>" (next meal the recipe suits), Change opens a plain list. Logs with full macros.
- Koach line only when it earns it: over today's calories, covers most of the protein left (not before the first meal), or carbs on a training day when low.
- How to make it on a planned meal opens the Keel recipe when the plan used one by name; planner told to keep guide names exact.
- Planner bug fixed: drinks no longer offered as a meal (removed from the guide, and any coffee/tea "meal" under 200 kcal is dropped).
- To do: photos for the other 20 (Darren via ChatGPT).

## 104. Today ticks not matching (Darren, 14 Dec evening: protein met but not ticked on the Keel button)
- Status: PUSHED 14 Dec (p130, with 103).
- Real cause: the Keel button summed protein from food only (foodTotals({food})), so supplements ticked as taken (whey etc.) never counted, while Food's total includes them. Now uses the same total as Food.
- Darren's decision (19:35): protein counts as hit at 100% of target everywhere. Food's "On target" band was 90% (nutTarget lo), and Patterns, the daily-five protein tick and the weekly protein count also used 90%; all now 100%. The daily-five tick also counts supplements now.
- Recovery or mobility (Keel button) and the Recover tile on Today now tick for a breathing or recover session or a Pilates, yoga, stretch, mobility, sauna or cold class (were recovery sessions only; the Recover tile never ticked).
- Water uses that day's water target.
- Checked: Check in, Session, Meals (3 different meals, drinks excluded), Water all tick correctly. Bed on time can only tick once tomorrow's check-in records the bedtime; the hint now says so.

## 105. Event fuelling (Darren's 14 Dec notes)
- Status: PUSHED 14 Dec (p132). Preview: see fix 105 preview card.
- Any Big day with a start time, or a team match with a start time, gets a timeline from the start time and length (match 75 min, Hyrox 90, 5K 30, 10K 60, half 120, marathon 240).
- Normal start: dinner the evening before with a bit more starch; pre-event meal 3.5 h out; top-up 75 min out; last solid 45 min out; event; recovery plate within the hour; dinner (not after 22:00: a late event makes the recovery meal the dinner).
- Early start (before 10:30): the evening-before dinner is the main pre-event meal (carb-rich), bed early, light breakfast 2 h out.
- Shown as a card on Food (Log) under the summary, the day before and on the day; one row on Today ("Next: … at …") that opens the timeline. Next step lit, past steps fade. Steps with a Keel recipe open it.
- Meal planner: match days now say the event, start time and meal times; the day before an event says what tonight's dinner should be.
- Round 2 (Darren 20:33/20:54): rebuilt on the live Today. Fuelling is a bar closed by default (like Drinks): event, next step, start time; drops down to the timeline. Under the tiles on Today; beside Drinks on Food.
- Events in: team players get the coach's fixtures (with start time) automatically; anyone can add one from the + button (new Event tile: what, day, start time; More opens the full Big day form) or tell Koach ("Match Sunday at 2" adds it). Coach's fixture wins on the same day.
- Status now p132.

## 106. Recover rework (Darren's 14 Dec notes)
- Status: PUSHED 14 Dec (p133). Darren: we will see how the sessions feel once he uses them; tune from his feedback.
- Learn is a book icon top right of Recover; the Learn link at the bottom is gone.
- "Right now" under the header: 3 sessions picked by time of day and how close bed is (last 2.5 h before bed: calm bedtime ones only).
- Every session tagged Calm, Easy or Moderate, plus Bedtime where it suits bed. In the last 2.5 h before bed, Moderate and daytime ones fade with "Better earlier in the day".
- New group Pilates & yoga (Yoga flow moved in). 11 new sessions: Steady breathing, Belly breathing, Energising breath; Mindfulness, Sleep wind-down, Pre-match focus; Morning mobility, Upper body stretch; Pilates core, Bedtime Pilates, Bedtime yoga. 24 in all (was 13).

## 107. Mobility loop (Darren's 14 Dec notes)
- Status: PUSHED 14 Dec (p134).
- Body map (Mobility) counts by area from: follow-alongs (their stretches' areas), Recover sessions (areas per session: Loosen-out, Stretch, Yoga flow, Pilates core, Bedtime Pilates, Bedtime yoga, Morning mobility, Upper body stretch, Pre-game loosen), and classes in extras or "Already did something" (Pilates, yoga, stretch, foam roll). Old rough credit only used when a day has no detail.
- Koach's Made for today follow-along adds the 3 areas least covered in the last 14 days (fewer than 2 sessions), so it rotates; sore spots still left out. Chip "Missed lately: …"; the Recover row says the same. Lengths stay 10, 15, 20 min.

## 108. Follow-along step count (left from 99)
- Status: PUSHED 14 Dec (p135).
- The player counts stretches, not sides: "1 / 13" to match Made for today's 13 stretches (was "1 / 18"). Left and right of the same stretch share a number.

## 109. Swap a planned session for another type (Darren, 14 Dec 21:36)
- Status: PUSHED 14 Dec (p136). Built as a new session type B = Easy cycle (same minutes and core as the easy run), a Cycle/Run button beside Postpone and Move, and Easy cycle in Edit plan's Change to. Swim, row and walk swaps not built yet.
- Need: tomorrow's plan is Easy run plus core; he wants it as a cycle plus core. The plan types (strength, easy run, Hyrox, threshold, speed, rest, other) have no bike, and there's no simple swap.
- Build: a Swap on any planned session (Easy run to easy cycle, swim, row or brisk walk at the same effort and minutes; the core part stays). Shows as Adjusted, "was Easy run". Also by telling Koach ("swap tomorrow's run for a cycle").
- Linked up: Body map credits the bike (quads, glutes, calves) and the core, not running; training load, Keel ticks, Koach's lines and the meal plan treat it as the same easy session.

## 110. Edit a session (Darren, 14 Dec 21:49)
- Status: PUSHED 15 Dec (p138, staff c9u).
- Edit button (beside Postpone and Move) on easy and strength sessions not yet logged, today or later; replaces the 109 Cycle button. Sheet: activity (run E, cycle B, swim P, row Q, walk W; new types P, Q, W), minutes before the core block, exercises (change dose, remove, add from a list or your own). Activity change uses the plan adjust (Adjusted, Put back). Minutes and exercises saved per day in meta.sessEdits and used by the session card, sessionBrief, the step-by-step workout, the Body map (swim, row, walk credits added), load minutes, Koach and the coach dashboard names. "Put it back to the plan" clears both.
- Open any planned session and edit it: main activity (run, cycle, swim, row, walk), minutes, and add or remove exercises in the core or strength block. Body map, Koach, load and Keel work from what the session actually holds. The Cycle swap (109) becomes one option inside it.

## 111. Sick comes first on Today; paint the hours fills sleep, session and naps (Darren, 15 Dec 06:42)
- Status: PUSHED 15 Dec (p137, staff c9t) after Darren saw the previews and said yes.
- Sick: with a niggle at 3/10+, Today went to "Modify today." and the Plan note ("go ahead, but stop if the calf gets worse") and never reached sickness. Now sick outranks a niggle on Today's headline, Koach's words, the Plan note and the verdict the coach dashboard uses: "Look after yourself today. You're not well, so no training today." The niggle gets one line ("the rest will do the calf good too"; get it looked at if 5+). Once you've trained, the normal read comes back.
- Coach dashboard only saw sickness from the old sick.on flag, so current check-ins never showed. Now reads the current sick format too.
- Paint the hours: new Asleep (Sleep violet). Yesterday opens filled from what's logged: asleep before your wake time, asleep from the bed time you just put in at this morning's check-in (or saved), the session at its logged time and length as Training, extra sessions with a time, naps from Recover. Work hours from the check-in then fill what's left. Hours you painted before are never touched. Asleep doesn't count in the Yesterday row's work hours.
- Not tested on Darren's real data (cloud run, sample data only). Quick QA: no new failures; batch67 "Today says the same" and the screen-check overlaps were failing before this change.

## 112. Recipe photos (Darren's 20 ChatGPT photos, 15 Dec)
- Status: PUSHED 15 Dec (recipes r3, with 113). All 23 recipes have a photo (resized to 900 px JPG in p3/img/recipes).
- Farm Fry and stir-fry photos redone by Darren to match the recipes exactly (recipes r3).

## 113. Recipe page with sections (Darren, 15 Dec 13:52: "all on top of each other, no definition")
- Status: PUSHED 15 Dec (p139, with 112).
- Name, then meal, time and kcal on one line; cards with headings: What it adds to today (rings), Koach, Ingredients for one (amount column, line between rows), How to make it (numbered steps, folded). Add button pinned at the bottom of the sheet.

## 114. Food button on Today sometimes does nothing until a reload (Darren, 15 Dec)
- Status: PUSHED 15 Dec (p140).
- Could not reproduce on sample data (every route to Food worked). Safeguard: 500 ms after a Food tap, if Food isn't on screen the app re-renders Food; 600 ms later, if still not, it reloads onto #food. Covers a stuck hash (already #food but Today showing) and a render that throws once; both tested.
- Problem log: app errors, failed renders and Food misses are kept on the phone (localStorage kerr, last 20). You page shows "App problems noted on this phone (n)" only when there are some; sheet with Copy and Clear. Ask Darren to copy them to George next time something sticks.

## 115. Check-in wipes the sickness you just logged (found 15 Dec, pushed 15 Dec, p141)
- Darren logged himself unwell (worse than yesterday) and an Achilles niggle in this morning's check-in. Koach then said get the session in and mind the Achilles. Nothing about being sick.
- Cause, reproduced: "Feeling unwell" opens its own sheet, which saves the sickness. But the check-in itself still thinks you're well, so pressing Done saves "not sick" over it (sick: null). Koach only sees the niggle.
- Also: sickness doesn't carry to the next day any more (the old "Still unwell?" question was dropped in the check-in redesign), and before Done the Plan page can say "Get it in today." over "You're not well, so no training today".
- Fix: Done never clears sickness unless you tap "I'm feeling better"; the Unwell button and the check-in share one record; yesterday's sickness carries until "Better today"; Koach's headline and line always agree.

## 116. Calf and Achilles as separate injuries (asked 15 Dec, pushed 15 Dec, p141 / coach c9v)
- Darren: a calf and an Achilles injury are not the same thing; each needs its own pick and its own advice.
- Split "Calf / Achilles" into Calf and Achilles everywhere: the injury picker and body map in the check-in, Koach's lines, session swaps, How to mend it, Recover stretches, and Keel Staff physio and rehab plans.
- Achilles gets its own advice (e.g. no sprints, jumps or hills, calf raises held rather than bounced); calf keeps the current advice.
- Old entries saved as "Calf / Achilles" stay as they are in history; new ones pick one.

## 117. Background photo changes when you switch dark/light (asked 15 Dec, pushed 15 Dec, p142)
- Cause: dark and light had separate photo rotations (dark had 8, light 6, plus the 4 added 7 Dec), so the same day landed on a different photo.
- Fix: one rotation for both looks; the look only changes the tint. Campfire and embers drop out of the daily rotation (too dark under the light look); they stay on session cards.

## 118. Rotating photos on the loading screen (asked 15 Dec, not built)
- A different photo from the bank behind the Keel logo each time the app opens, cached so it doesn't slow the load.
- Waiting on the photo bank: task for Thu 17 Dec via Ciara (20 photos, mid-tones, work in both looks).

## 69 build (15 Dec, p142 / coach c9w / prem s6, pushed 15 Dec)
- Broken: Edit and Exercises on a finished session keep it Done (Edit opens the logged form with Cancel; Exercises opens the list). Future session asks "Doing it today?" (moves it to today; if already trained today it stays put). Rebuild has Back. Body map Custom weeks box on its own line. Staff physio buttons wrap on small phones. Staff Ask opens Patterns and Koach with the box in view.
- Looks and wording: Start/Open style B; Set time uses the Keel time bar; Part done · 30 of 60 min and Part done everywhere; 16-week grid full words and simpler key; Sleep sheet "no coffee after"; Charge sheet Heart rate and no Sick / run down; Start no longer shows a wrong length; Food patterns headings and gaps; no dead strip under closed sections; staff Add note style B, Squad trends opens at today and says tap; stretch sheet uses new body figures; temperatures readable in light; Drop it style B; Training done line readable; date pill fits with large text.
- Not done: Photos button on a finished session (removed earlier, not brought back); picks in day tabs and ranges stay as switches (DESIGN: switches have a grey track with a solid pick); meal plan settings, staff Messages and Test result, split squat buttons, All sets ticks, Nordic reps not checked.
- Fix 117 (same photo in both looks) in the same build.


## 119. Keel score is unfair on sick days and doesn't scale (raised 15 Dec, pushed 15 Dec, p146)
- Found: a sick day still counts as a training day, so the session holds 30 points and the best possible is 70. Rest days are fine (session swaps to easy movement). No way to say "couldn't train today". Each day type is written out by hand, so adding a part such as mindfulness means rewriting them all.
- Proposal (Keel score proposal page): one table of seven parts (Check-in, Move, Fuel, Water, Recover, Mind, Sleep), weights per day type (training, rest, sick, niggle, life got in the way, match), always out of 100; Move swaps to suit the day. Waiting on Darren's four calls.
- Darren's calls 15 Dec: Mind its own part (tap goes to Recover); life got in the way capped at twice a week (Mon to Sun); points split as proposed; match day asked about (built in, explained).
- Built: p8Kind adds sick, life and match; p8Build is one weight table (K126W), seven parts, always 100; Fuel = 70% protein + 30% meals; Mind = breathing and calm sessions; Life got in the way line on today's session card with Undo.
- Logo: app icon = option 1 (the Today circle, no k). Wordmark = option 5 (the word keel with the Today circle faded behind the k) in the header, gate, sign-in, load-up (circle fades in, water rises) and Keel Staff. Pushed 15 Dec, p146 / coach c9x.

## 120. Recipes get their own page (15 Dec, pushed p147)
- Darren 15 Dec: no recipe card (option A) on Food. Go with B (photo grid), a Recipes button beside What to eat that stands out (same style, not that colour), and a dedicated recipe page that's really nice.
- Built p147: Recipes pill beside What to eat (warm amber-to-pink edge). #recipes: Food back link, search, filters that wrap (For you, Saved, Breakfast, Lunch, Dinner, Snacks, Under 15 min), best pick for the next meal as a wide tile, then a two-across photo grid. #recipes/<id>: photo with the name on it, four quick facts, what it adds to today, Koach, ingredients, method open, sticky Add bar with Change meal. Add goes back to Food with it logged. Plan's Recipes pill and event fuelling steps now open these pages.
- Checks: batch68, 99, 65, journeys, first_paint pass; batch67 known fail only. Preview page published. Waiting on Darren.
- 15 Dec 23:10 Darren: tapping a recipe opened it half way down the page. Cause: the page kept the grid's scroll position. Fixed p148, pushed with 121: a recipe always opens at the top; back to Recipes returns to where you were in the grid.

## 121. Proper recipe steps and cook mode with timers (15 Dec, pushed p149)
- Darren 15 Dec 23:11: the steps aren't great in most cases (brownies just said "from the batch in the tin"). Wants step by step with timers.
- Built p149 / recipes r4: all 23 recipes rewritten step by step, with a timer (tm, seconds) on any step with waiting. Brownies are now the real batch (16 squares, 2 a serving, 45 min, numbers still for 2). Method shows a timer chip on timed steps and a Cook it step by step button.
- Cook mode: full screen, one step at a time, big text, Keel gradient segment bar, swipe or Back/Next. Timed steps show a Keel gradient ring you start yourself (Pause, Reset). Timers keep running when you move on, shown as a pill at the top. When one ends: three beeps, a buzz and a toast. Screen kept awake. Ingredients to peek at. Last screen: Add to your meal.
- Checks: batch68, 99, journeys, first_paint pass. Preview page published.

## 122. Food tile on Today sometimes doesn't open (16 Dec, pushed p150)
- Darren 16 Dec: first opening the app, pressing Food on Today does nothing, again and again. Press Water, it opens, come back and it jumps into Food. Happened 8 to 10 times.
- Couldn't make it fail here, so fixed every way it can go wrong (p150): the Food tile is found by where the finger pressed, so something see-through on top or the tile being redrawn mid-press can't swallow it; it opens on finger up; if the address says Food but Today is still showing, it's drawn again (any page, not just Food). A scroll over the tile doesn't open it. Water, Sleep and Charge tiles unchanged.
- Each time it has to step in, it notes it in App problems, so we can see what was getting in the way.
- No screen looks different. Checks pass.

## 123. 17 Dec review, Round 1: the 10 broken (Darren decided 18 Dec; PUSHED 18 Dec, p151 / coach c9y / prem s7)
- Darren's calls 18 Dec: no Charge or Koach verdict before check-in, headline "Check in first" opens it. Next batch = 10 broken + 16 repeats; Round 1 is the 10 broken, Round 2 the 16 repeats. Preview in light and dark before any push.
1. Today before check-in: Charge showed (45) and Koach said "26% under norm". Cause: a part-saved check-in (mood, stress, soreness only) gave a Charge while Check stayed unticked. Now Charge only exists once you've checked in (readiness needs ciDone), everywhere. Koach's headline says "Check in first ›" and tapping it opens the check-in.
2. Edit check-in: Fell asleep and Woke in the night showed nothing picked. Cause: the quick check-in threw those answers away on save. Now kept.
3. Paint the hours: the how-hard switch showed the last effort picked, not the one painted. Now it shows the painted effort. Grid now 06:00 to 24:00 (was 05 to 23) so a late bed fits and it stays three even rows.
4. Plan month: half-done sessions counted as done. Now "12 of 13 done so far, 1 part done".
5. Future days: "5 days since you trained, so build into it" ignored planned sessions before them. Planned sessions between today and that day now count.
6. What to eat: said macros on track when 344 kcal and fat over. Now says what's over and drops "Tell me what to make"; "I know what I'm having" stays.
7. Days on target: protein now a hit only at 100% of target; one target figure ("180 g target") instead of "175-180".
8. Patterns: "Both lower back" now "Lower back (both sides)". With 8 weeks logged but no link strong enough, Koach said links show "once there are about two weeks". Now: "8 weeks compared and no link holds up yet. That usually means things are steady." The bottom card that repeated it is gone. (The sample data sits right on the line for its one link, so it comes and goes between runs.)
9. Change answers and rebuild: started from blank answers, so "Nothing yet" and "Still needed: days a week" while Your goals showed 5 days. Now fills from the plan you're on. Shows "Keep my current plan" instead of a lilac Sign out.
10. Keel Staff: a player who told Keel "not training" was Unavailable in the list but not in the counts. Now Unavailable in every count; "Not training" chip gone. Koach's headline says the point ("3 unavailable today.") instead of "Evening.". S&C hold back now matches Limited (8 and 8 on the demo; it was 6 because not-training players fell out of the counts).

## 124. 17 Dec review, Round 2: the repeats (PUSHED 18 Dec, p152 / coach c9z)
- Darren 18 Dec: Round 2 = the 16 repeats. 4 of the 16 were done in 123 (future days, protein target, Patterns, Keel Staff counts). The other 12 here, plus the nightly live-check repeats.
1. Ask Koach button "on top of" every headline (live check, every night): the eyebrow and headline boxes ran underneath the button (padding), so the check saw an overlap. Boxes now stop short of it (margin). Looks the same; the 143 screen-check failures drop to 17.
2. Picks not blue (live check, every night): all were switches (6 wks, 15 min, 30 days, Today/Yesterday, Lunch...). DESIGN.md says switches have a solid pick; the check now knows a switch from a pick. live_check.js rebuilt.
3. Koach's evening read: no "No coffee after 2pm" after 2pm; after 5pm the headline is "Tonight sets up tomorrow."; Lock in and Feeling unwell are gone from the sheet (the old hide only worked on the old card). Koach's overview button stays (Darren, 18 Dec).
4. Heart rate: a number logged without a reading type (rhr) now opens showing it, not a blank count.
5. Slept: Edit check-in said "6.6 h", the morning check-in "6 h 38 m". Now h and m in both.
6. Checked in: "Take it easy"/"Go easy" and the sleep debt are amber, not red. How you feel shows (worked out from the sliders on older check-ins) instead of Quality, Energy, Mood, Stress, Soreness.
7. Copenhagen plank (any each-side hold): the left side says "Then switch, right side 30 s", not "Then C2 straight away, no rest".
8. All sets: done sets are neutral squares with a small Keel tick, not green blocks.
9. Session finish: "Save" when you're not on a team (and "Note (optional)"); "Back to the exercises" is a tinted pill.
10. Follow-along: no Back on the first move; the get-ready times sit on one line under the label.
11. Made for today: the body figure uses the Body map look (every muscle drawn, today's in Recover green), not solid blue blocks.
12. How you spend your days: Farm, Desk, Driving, Family, the same names as the check-in.
13. Your goals: "Week 10 of 16 · to 31 Jan" kept together; Send feedback's arrow at the right edge.
14. Keel Staff player page: load "2,181", usual "2,271".
- Checks 18 Dec: all pass except the known Batch 67 one. Screen check 17 left, all there before: the date pill and Food "Today" cut off at 280 px large text, Food "low" under its i, Body map "Custom" off the edge. Tap walk 0. Dates 0.

## KOACH.md added 19 Dec (rulebook only, no app change)
- Darren, Evan, Denise and Kieran agreed the Koach rulebook (four loops: Today, This week, This block, The goal; nutrition and recovery; 43 test situations). Now KOACH.md in the repo. Build order: Loop 2 (Sunday review, catch-up, back from sick by how bad, sick-day food) first, each with its tests, preview before push.

## 125. Recovery timers have no Keel colour (Darren, 18 Dec night; PUSHED 19 Dec)
- Box breathing, Stretch, Ice bath, Body scan and the rest ran on a plain grey circle with a number. Now the same Keel gradient ring as the gym timers runs down each step round the circle (p153). Breathing orb still grows and shrinks inside it.

## 126. Koach's week loop, KOACH.md stage A (PUSHED 19 Dec, p154; review window Sunday 5pm to Monday noon, Darren 19 Dec)
- Missed session (T9, P4): from 7pm, if the day's session isn't done, Koach's headline says "No Hyrox class today. ›"; tapping it gives four reasons (Work, Family, Tired or sore, Didn't fancy it); then "Noted: work. Sunday's review sorts the week; nothing moves before then." Nothing in the plan moves mid-week.
- Back from sick by how bad (T2, W5): one-day headache, back to normal next day, no cap. Cold, flu or stomach bug of 2 to 6 days: day 1 back 60% ("Welcome back... Don't chase what you missed"), days 2 to 3 80% ("Building back"), normal day 4. A week or more, or a fever: an easy week at 60%, then 80%, then normal. The session cap follows it.
- Food while sick (N10, N12): no targets judged (nothing over or under), a note at the top of Food, and Koach's Food line gives the sickness food advice instead of "X g protein to go". Ramp days eat like a rest or light day.
- Sunday review (W1 to W4, W7, W8, P4): from 5pm Sunday to noon Monday, Koach's headline says "Your week: 3 of 5. ›" (or "5 from 5 this week."). The review: what was done, each missed session with its reason, and next week. Proposals: a missed key session goes into next week once, on a free day not next to a hard one, the easy ones dropped; two weeks behind in a row: said straight, with fewer sessions next week; Charge low 5 of 6 days: an easier week; one missed for work: nothing changes; a sick week: no catching up. "Yes, change next week" applies it through the normal plan changes (marked Koach, undoable); "Not this week" is remembered and not asked again that week.
- Tests: tools/qa/koach_check.py, 37 checks from the KOACH.md table (rows 1, 5, 6, 14 to 17, 19 to 22, 24, 39), in run_all. All pass; the rest of the checks as before (Batch 67 known, 17 old screen items).

## 134 (PUSHED 22 Dec as p162): food and drink logging, pick the time as you log (Darren 19 Dec)
- Now: log food or a drink, wait for it to save, then open it again to change the time. Two meals logged at 6pm both land as dinner, though one was lunch and one a snack, so each needs log, wait, adjust, repeat.
- Wanted: the time (and so the meal) is a simple pick in the log sheet itself, before saving, on every way of logging (photo, voice, type, favourites, drinks). Each item in one go can have its own time. Same time picker everywhere (DESIGN.md: same pickers and time bar app-wide).
- Favourites come first: that's how Darren logs most of the time (breakfast this morning), not voice. The time pick has to be right there on the favourites list, one tap, and each favourite should start at its usual meal and time (porridge at breakfast) so most of the time there's nothing to change. Voice catching "at lunch" is a bonus, not the main way. Typing, a photo, or voice with no time said: the same one-tap time pick shows before it saves, set to now and the meal that fits the clock. Nothing saves without a time you've seen.

## 127 (PUSHED 21 Dec as p155): Today and Plan disagree after being sick
Darren's screenshots 21 Dec, 19:31. Today: "Easy week first. 7 days off... about 60%, pick the plan back up next Monday." Plan, same minute: "Look after yourself today. You're not well, so rest from training..." plus "7 days since you trained, so build into it", with the full Week 6 Build session (60 min, 8 exercises) and Start.
Causes found:
- The old P1 sick verdict in rVerdict (app.js ~2963) checks d.sick.types but ignores sick.better, so it still says "rest" after the check-in says he's better. Fix 126 only wired the week loop into Today's headline; Plan still used the old line.
- "N days since you trained, so build into it" is tacked onto the sick line, so it says rest and build in the one breath.
- The 60% ramp only caps Charge and food targets. The session on Plan is still the full one, so "easy week" isn't reflected in what he's asked to do.
To do: one Koach voice on Today and Plan (same headline and body from the week loop); sick line respects "better"; on ramp days the session card and player show the easy version (sets and time scaled to the ramp %, labelled "Easy week, about 60%"); add checks that Today and Plan never contradict.

## 128 (PUSHED 22 Dec as p156): Body map uses the real anatomy render (re-rendered sharper: 737x1845, was 447x1112 and blurry on phones)
Progress › Body map draws the Z-Anatomy render with Darren's GPT head (front and back, p3/img/bodymap/front|back.webp) and a group map (front|back_g.png, red = BM_M group). Only neglected (pink) and light (amber) muscles are tinted, soft fill plus crisp outline; covered stays grey; the tapped muscle is outlined Keel blue. Tapping the figure opens the muscle (nearest muscle within a few pixels). BM2_C neglected/light now pink/amber to match. Check: tools/qa/bodymap3.py. Assets rebuilt by tools/bodymap/build_assets.py. Credit line needed for Z-Anatomy (CC BY-SA 4.0) before launch.
Still old drawing: mobility session body (kqMobBody) and niggle picker (p3BpFig).

## 129 (PUSHED 22 Dec as p157): 10-minute loosen-out (follow-along) issues, from Darren's session
- Voice reads only the first line of how to do each move. If the steps are 1, 2 and 3, it says 1 and stops, so he had to read 2 and 3 himself while getting into position. It should read every step.
- It stalled at the start: after pressing play he had to press "I'm ready" to get going. Play should start it and run straight through; "I'm ready" is only there to skip the countdown or the change-over gap.
- He finished the whole session, but Recover on Today didn't tick off. Finishing a follow-along must log it and fill the Recover ring.
New check tools/qa/every_session.py plays every guided session start to finish (7 follow-alongs, 71 recovery sessions at every length): starts on its own, every step has words and time, voice says each step in full, reaches the end, logs, ticks Recover or Mind. 386 checks pass; with the old bugs put back it fails 62, so it does catch them. Also guarded a late voice call after a session is closed.

## 130 (PUSHED 22 Dec as p161): Finished strength session still says "carry on"
Darren's screenshots 22 Dec 08:53, Week 6 Build legs session, 17 of 17 sets done, logged Done 37 min, felt 7/10. The session sheet still shows a big "Carry on" button with "0 sets to go", and closing it shows the toast "Saved where you are. Tap Start to pick up again." Once every set is done the sheet should say it's finished (e.g. "All done" plus Edit), with no Carry on and no "saved where you are" toast.

## 131 Body map: every muscle shows a state, abs and gaps, neck join (PUSHED 22 Dec as p158)
- Covered muscles are left grey, so they look like "no state". Give covered its own colour.
- Abs barely colour: rectus abdominis sits under the sheath in the 3D model. Colour the sheath area as abs.
- About a fifth of the figure (front 19%, back 16%) is in no group: IT band (big on the back), neck (platysma, SCM), hands, feet. IT band and neck to get groups; hands and feet stay neutral.
- Manual labour: farm days with tasks are credited per task; days with only a farm score of 3+ get a heavy-day package; scores 1 to 2 count nothing. Add small credit for light days and show "what counted" in the card.
- Neck join: visible seam and white edge slivers where the head meets the body, worst on the back. Softer, longer fade and tone match.
- Preview front and back, light and dark, before any push.
- Built: covered = soft green; abs from the sheath band; lower back band under the lats' fascia; new groups Neck, IT band, Feet and ankles; hands into grip; small hidden muscles to the nearest group. Light farm days (1-2) count; map shows when only farm work counted. Neck: long fade, no slivers, no edge line on the new neck. Check: tools/qa/bodymap131.py.

## 132 Niggle picker and mobility "areas this works" on the new anatomy figure (PUSHED 22 Dec as p159)
- Niggle picker (p3BodyPick): swap the old drawing for the anatomy figure. Tap gives muscle and side (left or right of the figure's centre). Knee, ankle, foot, Achilles and neck become tap zones on the figure. A marked niggle tints that muscle on that side only.
- Add niggle names for the new areas: Neck, IT band, Foot / ankle. Old saved niggles keep working (same keys).
- Mobility "areas this works" (kqMobBody): small anatomy figure, worked areas tinted green; map region names (hips, ankles, neck...) onto the groups, including the new ones.
- Preview both looks, front and back, before any push.
- Z-Anatomy credit line: Darren's call 22 Dec, left out for now, to be decided later.

## 133 Food tab says what kind of day it is, and why; real session in the sick week gets training food (PUSHED 22 Dec as p160)
- Darren couldn't tell if today counted as training. Added a line above the ring: "Training day · session logged" (or the reason).
- Real cause of his 100 g: rule N12 (back from sick) cut food to rest-day targets on 60% ramp days even after a full strength session (17/17, 7/10). Now a real session that day (done, not rated 4 or under) gets full training-day targets. If the targets are eased, the line says "Rest targets · easy week after being sick". Check: tools/qa/food133.py.
- 130 built: all sets done shows "Finish and save" (or "In your log" once saved), never "Carry on, 0 sets to go". Closing with the X: all sets done = saved as done; half or more = saved as partly done (counts as a training day, Carry on still works); under half = progress kept, nothing logged. Also fixed: "Saved where you are" didn't actually save (it switched the session off before saving). Check: tools/qa/session130.py.

## 134 built (22 Dec)
- Nothing logs to today without a time you've seen. Voice, typing, photo, frequent foods, copies: one "When did you have it?" step with each item's meal and time (best guess: the meal you said at its usual time if that's passed, else now). Tap an item to change meal or time; "Same time for all"; cancel logs nothing.
- Favourites: each dish shows when it goes in ("Breakfast · 08:00", its own meal at its usual time). + logs it in one tap, no extra step. "Had it" chip at the top sets a different time for the next dish. Opening a dish starts at its own meal with the time bar under the meal chips; the button says "Add to breakfast at 08:00".
- Drinks keep their own Had it time and log straight away. Plan "eaten" ticks unchanged.
- Favourites list opens on All (Darren 22 Dec).
- Check: tools/qa/logtime134.py.

## 135 (PUSHED 23 Dec as p163): Koach Stage B, events and niggle suggestions
- Event types: match, Hyrox, 5K, 10K, half, marathon, CrossFit, hike, challenge, cycling, swim/tri, other (guessed from the name).
- Target or regular on both event forms; a match defaults to regular, the rest to target (Darren 22 Dec).
- Day before any event: the planned session becomes a primer (team/power events) or a shakeout run (races, hikes), timed from the start: best done 30 to 22 hours before, shown on the card. One question: "The rest of today on the farm?" Normal = full primer (mobility, 4 sprints, jumps, one fast lift, 15-20 min); Heavy day ahead = short (mobility + 3 sprints, no lifting); Already had a heavy day = loosen + easy strides. Under 18 hours to go = just a loosen and an early night. The answer is saved with the session (Darren 23 Dec).
- Day after a regular event about 50%; target: two days out 70%, day after rest. Event day: the event is the session. Never heavier than the sick ramp already made it.
- Food by type (N3): 5K, 10K and challenges eat like a training day; half marathon carbs +15%; marathon carbs +30%, kcal +15%; hike +20%. Day before a long or target Hyrox: carbs up to match-day level.
- Koach leads with the event on Today and Plan on those days (a Sunday review prompt still wins).
- Niggles: nothing swaps by itself any more. Koach suggests the swap ("Want the swap?") with "Yes, swap it"; 8/10 says rest and get it looked at, still your call (Darren 22 Dec).
- Old checks (batch64, batch67, session_rules) now test the swaps once accepted. Check: tools/qa/koach135.py.

## 136 (PUSHED 23 Dec as p164): IT band niggles get their own mend advice
- Do: side-lying leg raises, glute bridges, gentle foam roll on the front and back of the thigh. Don't: downhill or cambered running, pushing through outside-knee pain. Back to running when brisk walking and 10 single-leg squats are pain-free. Counts as a leg niggle for swap suggestions. Check: tools/qa/itband136.py.

## 137 (PUSHED 23 Dec as p165): an easy session during the sick-week ramp still lifts food to light-day targets
- Darren cancelled the Hyrox class, did an easy session rated 4/10 and logged it; carbs stayed at 100 g (rest). The ramp easing only stood back for sessions rated 5+. Now any logged session counts, and the day type decides the food: easy = light day (125 g carbs), proper = training (150 g). With nothing logged the ramp still holds food at rest targets. Check: tools/qa/food133.py.

## 138 (open, 23 Dec): "Did this instead?"
- When you log a different session on a day with something planned (e.g. an easy run instead of the Hyrox class), offer one tap: "Did this instead of the Hyrox class?" so the planned card is marked swapped, not missed.

## 139 (PROPOSED 23 Dec, mock-up shown): You page brought up to the standard of the other pages
- Header like Recover (name, goal and club, 16-week bar, three month numbers); plan settings as a 2x2 tile grid like Progress; everything else as Recover-style rows (icon, name, one-line status, chip or arrow); no inline fold-outs (Team, Appearance open sheets); sign out as quiet text at the bottom; privacy note under Your data. Mock-up: https://claude.ai/artifact/GLUG7oLT32fXfKwzY3kuR8

## 140 (PUSHED 23 Dec, p166): Today's Food tile reads 94% when he's 442 kcal over
- Built: tile shows how many of protein, carbs and fat are within 10% of target (3/3) in plain colour, with a two-word note. First version with bars rejected ("awful").
- The tile isn't calories. It's the average of kcal, protein, carbs and fat, each capped at 100%, counting food only (drinks with calories left out, from fix 102). So it tops out near 100 and can't show "over". The Food tab says 3,372 / 2,930. Proposal: tile shows the same calories figure as the Food tab (115%), and a short note under it when over ("442 over").

## 141 (PUSHED 24 Dec with 142, p167): Ask Koach errors on a full session request
- Built: session requests go to 142 with room for a long reply; a normal answer that runs long is kept, not thrown away.
- Ask Koach caps its reply at 900 tokens and wants it back as JSON. A full compromised running class (sled, SkiErg, rower, wall balls) runs past that, the reply is cut short, the JSON breaks, and it shows "Could not work that out. Try again." Every retry hits the same wall. Fix: allow a longer reply when he asks for a session, keep whatever text came back if it's cut short, and offer "Put it on tomorrow" so it lands as the planned session.

## 142 (stage 1 PUSHED 24 Dec, p167): Koach can change the plan from chat
- Stage 1 built: ask for a session, Koach drafts it (date from your words, tomorrow if none), card with Do it / Change it / Bin it. Do it puts it on that day (type changes if needed, food follows), day card and sheet show Koach's session. Stage 2 (whole week) still to do.
- Known gap: the Koach line at the top of the day still names the session by type (e.g. "Hyrox class Thursday").
- Ask Koach only answers today. Darren wants to talk to it and have it act: "build me a compromised running class for tomorrow", "scrap this week, I've only 2 days, you pick", "here's what I want".
- Koach reads the request, drafts the change (one session or the whole week) inside the plan rules (niggles, sick ramp, match week, 80/20), shows it as a card with before/after, and it's only saved on "Do it". "Change it" goes back to the chat.
- Absorbs 141 (a session request becomes a plan change, not a long text reply).
- Food targets follow the new plan automatically.

## 143 (PUSHED 24 Dec, p168): painting the day misses a logged session, and Training sits behind More
- A session only painted in if a start time had been typed. The hour it starts in is painted too (Darren, 24 Dec). Now: the time you gave, else the planned training time, else a guess from when it was saved.
- All activities (Training, Asleep, On feet, House, Rest) show at once. No More button.

## 144 (PUSHED 24 Dec, p169): the 23 Dec review batch (12 items, Darren's call)
- Bedtime: once tonight's time has passed (after midnight too), Today, Koach's read, the Keel and Sleep sheets, the toast and Patterns say "Bed as soon as you can". Same for a wind-down time that has gone.
- Protein: a hit only at 100%, on the Today Food tile, the Food "i" sheet and Koach's "closes the gap" lines. Going over protein never marks the day down. Carbs and fat keep 10%.
- Repeats: dark digits stop at the water; Log sheet's last four in one slim row ("Unwell"); no greyed-out main button on Check-in or Unwell; month key lists only what's on show, "Your own" included; same date pill on Day, Week and Month, and "Today" instead of the bare arrow; one name per exercise (split squat, back foot up; Nordic curl); follow-along buttons in one centred row; Training day line and Supps text inset; Drinks above the meals with a full-width Add row; 2,700 with its comma.
- Check: tools/qa/batch144.py, in run_all.
- The other 21 items from the 23 Dec review wait (in the Keel app review doc).
