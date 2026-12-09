# AI Usage Log

This log records where we used AI tools in the project, what we used them for, and how we checked the result. Nothing produced by AI was merged without passing our checks and a team review.

## How we verify AI output
- `flake8 src tests features` must be clean
- `pytest --cov=src` must pass with coverage at 80% or more
- `behave` must pass every scenario
- CI must be green on the pull request, and a teammate must review it
- For UI changes, we open the app in a browser and try the feature by hand

## Entries

| Date | Member | Tool | What we asked for | What we kept / changed | How we checked |
|---|---|---|---|---|---|
| Sprints 1-3 | Bilal Waleed | AI coding assistant | Help with the booking features, the UI and their tests (PR #2) | Kept code only after it matched the backlog's acceptance criteria | pytest, behave, CI, manual test in browser |
| Sprint 4 | Bilal Waleed | AI coding assistant | Coverage gate in CI, Given-When-Then wording for the backlog, deployment config for Render | Kept the CI gate and `render.yaml`; checked each criterion against the code's real messages and rules | CI, flake8, pytest with coverage, behave |
| Sprints 2-4 | Shahd Alaa | AI assistant | Drafting and refining sprint coordination, user stories, and documentation guidance | Kept suggestions adapted to our repo structure, sprint backlog, and team workflow | Manual review against project requirements, Jira board, and GitHub checks |
| Sprint 4 | Reem Taher | AI assistant | Formulating user testing questions and structuring peer usability feedback documentation | Kept targeted usability questions and adapted the final feedback summary to reflect the actual peer review | Conducted live peer check on the live app and verified documentation formatting |
| Sprint 4 | Youstina Nady | AI coding assistant | Implement conflict alert when clicking booked/blocked slots (SCRUM-34) and review slot/booking logic | Added conflict alert handling in index.html for booked/blocked slots | Ran 55 pytest checks, verified CI status, and merged PR #24 |
| Sprint 4 | Reem Taher | Gemini | UI status badges (`Booked` / `Blocked`) for SCRUM-33 in `index.html`, `my_bookings.html`, and `style.css` | Kept safe DOM creation using `textContent` and adapted badge CSS colors to match the existing theme | Verified in browser, confirmed green CI checks (`flake8`, `pytest`, `behave`), and team PR review |

## Adding your entry
Each member adds a row for any part of their work where they used AI: the date or sprint, your name, the tool, what you asked for, what you kept or changed, and how you checked it. If you did not use AI for your part, add a row saying so.

## What we learned
- AI suggestions were a starting point; every rule had to be checked against the backlog's acceptance criteria.
- Tests caught mistakes quickly, so we asked for tests before trusting any suggested code.
