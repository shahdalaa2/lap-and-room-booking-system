# Final Demo Plan (10 min demo + 5 min Q&A)

Everyone must speak. Put a name next to each part.

| Minutes | Content | Speaker |
|---|---|---|
| 0-1 | Problem, users and product vision | PO: |
| 1-6 | Live demo following one user journey (no slides) | |
| 6-8 | Engineering: CI run, tests, one Gherkin scenario passing | |
| 8-10 | Jira board, velocity/burndown, what feedback changed, top retro lesson | SM: |
| 10-15 | Questions to any member | everyone |

## Live demo steps
Start the app with `python src/app.py` and pick a future date.

1. Browse resources, filter by "Room", and show the availability grid (click a green slot to book it).
2. As a Student, book Project Room A101 at 10:00 for 1 hour.
3. Book the same slot again: rejected (time conflict).
4. Book 2 more hours as the same student: rejected (daily limit).
5. Switch to Lab Admin, tick "Block slot" and block a free time.
6. Open "My bookings" and cancel a booking.

## Likely questions
- **Is there a login?** No. The app trusts the chosen name and role. It is story US12.
- **Are bookings saved?** No. They are kept in memory and lost on restart. Story US13.
- **Can you book a past date?** Yes, for now. Story US11.
