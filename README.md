# Lab & Room Booking System

A simple web app for booking project rooms, lab PCs, and hardware kits (like Arduino kits), while preventing double bookings and limiting daily hours per student.

## Project Structure
- `src/` – Flask app (`app.py`) and booking rules (`booking_service.py`)
- `tests/` – unit and API tests (`pytest`)
- `features/` – Gherkin BDD scenarios and steps (`behave`)
- `docs/` – vision, definition of done, and weekly work
- `.github/workflows/ci.yml` – lint, tests, BDD and Docker build on pull requests

## Install and Run
```
git clone https://github.com/shahdalaa2/lap-and-room-booking-system.git
cd lap-and-room-booking-system
pip install -r requirements.txt
python src/app.py
```
The app runs on http://127.0.0.1:5000

The web page is `src/templates/index.html`.

## Test
```
flake8 src tests features
pytest
behave
```

## Run with Docker
```
docker build -t booking-system .
docker run -p 5000:5000 booking-system
```

## What Is Still Left for the Team
- **Agile & Jira:** every member has merged pull requests and tests, rotate PO and SM at the start of Sprint 3, keep Jira up to date (at least 15 stories with points and acceptance criteria, 5 Sprints with goals/reviews/retros, burndown or velocity), and add the instructor and TA to GitHub and Jira.
- **Feedback, release & demo:** add feedback from at least 3 real users in `feedback.md`, update the backlog/app, add tag `v1.0`, and prepare the demo (10 minutes + 5 minutes Q&A) and peer evaluation forms.
