# Code Tasks for the Team

The brief gives no Engineering quality marks to a member with no merged code. Each task below is small.
Do your own task, from your own GitHub account, and make sure you can explain it.

| Member | Task | Where to look |
|---|---|---|
| Dareen | US11: reject bookings and blocks for a date that has passed | `create_booking` and `block_slot` in `src/booking_service.py` |
| Reem | "Ali" and "ali " must count as the same person for the 2-hour daily limit | `get_user_daily_hours` in `src/booking_service.py` |
| Youstina | Blocking a slot must stay within 08:00-20:00 and last at least 1 hour | `block_slot` in `src/booking_service.py` |

## Steps (start after the current pull request is merged)
1. `git checkout main` then `git pull`
2. `git checkout -b feature/<short-name>`
3. Write a test in `tests/test_booking_service.py`, run `pytest`, and see it **fail**.
4. `git add tests` then `git commit -m "Add failing test for ..."`
5. Write the code until `pytest` passes. Also run `behave` and `flake8 src tests features`.
6. `git add src` then `git commit -m "..."`
7. `git push -u origin feature/<short-name>` and open a pull request.
8. Ask a teammate to review it, then merge when the checks are green.

Also move your Jira task to Done only after the merge.
