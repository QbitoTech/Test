# Family OS: evening email review (13 Dec 2026)

Status: decisions from the review session. Nothing has been changed in the real generator or Notion yet.

## 1. Email structure (agreed)

Subject: `[FamilyOS] Sat 12 Dec — Tyres, hair, and a calm Saturday` (format unchanged).

| # | Section | Decision |
|---|---|---|
| 1 | Opening and weather | Two warm sentences, "warm but tighter" tone. Weather advice first, numbers after. Mention the day's plans only when the weather changes something. |
| 2 | Before tomorrow | Only when there is something to prep. Short checklist with an owner ("Jakub: keys + booking ref"). Covers early starts, packing, chores, charging, fuel, errands, and urgent deadlines (e.g. credit card payment). Prep only, no repeated times. |
| 3 | Tomorrow, by person | By person. Item = time + short phrase. Free people merged into one line ("Alex & Hugo: free day"). Open tasks listed once under the person who must act. Homework nudges dropped. |
| 4 | Your PT | Removed. |
| 5 | Dinner | Removed. |
| 6 | Week ahead | Next 7 days, "Mon 14: …". School events, bills/deadlines, bins/chores, family plans. Actions marked. Empty days skipped. |
| 7 | Places nearby | Removed. |
| 8 | Something to watch | Removed. |
| 9 | Sign-off | None. |
| - | Christmas presents block | Removed (it appeared in the Tue 8 Dec email). Do not add it back. |

## 2. Current timetable (replaces the June 2026 tables)

### Hugo (Year 6)
| Day | To school | After school | Home / pickup |
|---|---|---|---|
| Mon | Walks alone | Choir until 16:15 | Jakub collects at 16:15, drives to sword school (martial arts, Rochford) 17:00–18:00, Jakub collects again |
| Tue | Cycles alone | Drama club until 16:15 | Walks or cycles home alone. No pickup. |
| Wed | Cycles alone | Finishes 15:15 | Home alone |
| Thu | Cycles alone | Normal finish | Cycles home alone. No tutor, no Ali (childminder). |
| Fri | Cycles alone | Nothing | Cycles home alone |
| Sat | | Swimming 12:05, tennis 13:00 (David Lloyd) | Both still on, missing from the calendar |
| Sun | | Free | |

Phone-charge reminder: on Mon, Tue, Wed, Thu evenings (night before any day he cycles).
Lunch: packed lunch every school day except bought-lunch days (this week: packed Mon–Wed, bought Thu 17 and Fri 18 Dec). Not yet re-checked: Wed 18:00 online Book Club.

### Alex (Year 10)
| Day | School | After school | Who |
|---|---|---|---|
| Mon | Cycles both ways | Tutor 17:00–18:00 | Walks there, Marta collects |
| Tue | Cycles both ways | Climbing training 18:00–19:00 (IndiRock) | Jakub drops, Marta collects |
| Wed | Cycles both ways | Free | |
| Thu | Cycles both ways | Climbing 17:00–18:00 (IndiRock) | Jakub drops, Marta collects. Jakub no longer climbs (stays with Hugo). |
| Fri | Cycles both ways | Free | |
| Sat | | Swimming 10:30, 1 hr (David Lloyd), sometimes a quick gym session first | |
| Sun | | Nothing (IndiRock voluntary job ended) | |

### Marta
| Day | Pattern |
|---|---|
| Mon | DLTC all day; collects Alex from tutor 18:00 |
| Tue | NHS away (Maldon/Chelmsford); home in time to collect Alex at 19:00; car charged the night before |
| Wed | NHS away, back late; car charged the night before; Jakub solo with the boys |
| Thu | Home by 18:00 (collects Alex), private clients later |
| Fri | Half NHS, half DLTC |
| Sat | David Lloyd with the boys |

### Jakub
- WFH 08:00–16:00 weekdays. No school drop-offs (Hugo cycles).
- Lunchtime runs a few times a week.
- Sat Parkrun is no longer a regular slot (read it from the calendar).
- Mon: collects Hugo 16:15, martial arts run 17:00–18:00. Tue and Thu: drops Alex at IndiRock, no longer climbs.
- Alex's climbing drop-off: leave 30 min before the start. Tue: leave 17:30 for the 18:00 training. Thu: assume leave 16:30 for the 17:00 session (not yet confirmed). Show the leave time in the email, not the training time.

## 3. Stale items found in the Tue 1, Tue 8 and Sat 12 Dec emails

1. Tue 1 and Tue 8: "Jakub picking Hugo up at 4:15pm" after drama club. Wrong: Hugo walks or cycles home.
2. Tue 8: "Alex: no calendar commitments" but also "climbing at IndiRock with Alex". Alex has training 18:00–19:00 and Jakub no longer climbs.
3. Tue 1 and Tue 8: Marta "back late, around 21:30", so Jakub solo. She collects Alex at 19:00.
4. Tue 1: Hugo's Thursday tutor 4–6pm and the choir at 4:30pm. There is no tutor.
5. Sat 12: "Alex and Hugo: nothing scheduled". Alex swims 10:30; Hugo swims 12:05 and has tennis 13:00.
6. Sat 12: Monday had no pickup or drop-off lines (Jakub collects Hugo 16:15 and runs the martial arts trips; Marta collects Alex 18:00).
7. Tue 8: "Marta is at NHS today" (should be "tomorrow").
8. Morning drop-off lines never appear in any email (now mostly irrelevant: both boys cycle or walk).
9. The June holiday table (both boys on holiday until Sept) still overrides school logistics. It must be updated for the Christmas break.

## 4. Action plan

1. Find the generator (`writeFamilyDraft`, `~/FamilyOS/context/*.md`, Apps Script "Family OS Autosend") and check which copy of the context it reads.
2. Replace the June tables with section 2 above in `family.md` / `activities.md` (and the Notion copy).
3. Remove the "piggyback Jakub's climbing on Alex's slots" rule.
4. Update the holiday table for the Christmas break.
5. Writer: stop assuming pickups. Read the calendar first, then this table, and print "pickup unassigned" in Before tomorrow when neither names anyone.
6. Writer: also read the weekly table so Sat swimming/tennis appear when the calendar lacks them.
7. Writer: use "tomorrow", never "today", for the planned day.
8. Apply the section structure in part 1.
9. Add a "table last updated" date; add a one-line warning when it is over 6 weeks old.
10. Hugo's card shows a "Lunch" line every school day ("Packed lunch" or "School-bought, no box"). Before tomorrow lists "Hugo: pack lunchbox" only on packed days. Detect bought days from Family calendar events titled "Hugo – paid school lunch" or "Hugo – school dinner (bought lunch)" (match "lunch" or "dinner"); the old "School Lunch - Summer Menu" title no longer applies.
11. Test: regenerate Mon 14 and Tue 15 Dec and send to Jakub only.

## 5. Still open

- Whether the Christmas present orders were placed (18 Dec delivery cut-off); the block vanished from the 12 Dec email.
- Hugo's Wed Book Club and lunchbox rule.
- Where the generator and the live context files are.
- Visual redesign (HTML layout) not yet discussed.

## 6. Email format (confirmed on phone, 13 Dec)

- Template: `email-template/render.py`, data in `email-template/sample-tue-15-dec.json`.
- Use only basic HTML elements (p, h2, h3, ul/li, b, span). No div layouts, no tables, no backgrounds, no fixed widths: Spark's composer flattened or rewrote those, and drafts lose background styles.
- Times on one line with the text ("08:00 – 16:00 WFH"). ACTION is plain bold red text.
- Do not open a real [FamilyOS] draft in Spark's composer before it sends: it can rewrite the layout.
- Weather: api.open-meteo.com is now allowed in the session environment (lat 51.54, lon 0.65).
- Tomorrow's email (Tue 15 Dec) is built from fresh calendar data at 19:00 and checked with Jakub before the tagged draft is created.
