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

Pages: `/` (book and see availability) and `/my-bookings`.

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

## Team Documents
- [Remaining tasks](docs/project/remaining-tasks.md)
- [Product backlog](docs/project/backlog.md)
- [Team code tasks](docs/project/team-tasks.md)
- [Demo plan](docs/project/demo-script.md)
- [User feedback](docs/project/feedback.md)
