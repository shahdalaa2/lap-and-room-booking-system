# Final Demo Plan (10 min demo + 5 min Q&A)

Every member speaks. The speakers below are a suggestion: change them to match who did what.

| Minutes | Content | Speaker |
|---|---|---|
| 0-1 | Problem, users and vision | PO |
| 1-3.5 | Live demo: student journey | Dareen |
| 3.5-6 | Live demo: admin block and My bookings | Bilal |
| 6-7 | CI run and Docker | Reem |
| 7-8 | Tests and one Gherkin scenario | Shahd |
| 8-10 | Jira, velocity/burndown, feedback changes, top retro lesson | SM |
| 10-15 | Questions to any member | everyone |

## What to say

**Problem and vision (PO).** "Rooms, lab PCs and hardware kits are booked on paper, which causes clashes
and idle rooms. Our users are students, teaching assistants and lab admins. Our app shows availability,
prevents overlaps, limits students to 2 hours a day and lets admins block slots."

**Student journey.** Start with `python src/app.py` and pick a future date.
1. Browse the cards and filter by "Room".
2. Click a green slot in the availability grid and book 1 hour.
3. Book the same slot again: show the conflict message.
4. Book 2 more hours as the same student: show the daily limit message.

**Admin and My bookings.**
1. Switch to Lab Admin, tick "Block slot" and block a free time; show the grey slot.
2. Switch back to Student, open "My bookings" and cancel the booking.

**CI and Docker.** Open a merged pull request, show its checks, then `.github/workflows/ci.yml`:
flake8, pytest, behave and a Docker build.

**Tests.** Run `pytest` and `behave`. Open `features/booking.feature` and read
"Double booking the same resource is prevented" as Given / When / Then.

**Process (SM).** Show the Jira board and chart. Say what really changed because of feedback and one
lesson from the retrospectives.

## Likely questions
- **How do you stop overlaps?** Two bookings on the same resource and date clash if the new one starts
  before the old one ends and ends after the old one starts (`_has_overlap`).
- **How is the daily limit checked?** The student's hours for that date are added up
  (`get_user_daily_hours`); more than 2 is rejected.
- **Where did you use TDD?** Show a test commit followed by its code commit in the history.
- **Is there a login?** No. The app trusts the chosen name and role (US12).
- **Are bookings saved?** No. They are kept in memory and lost on restart (US13).
- **Can you book a past date?** Check the app on demo day; this is story US11.
