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
pytest --cov=src --cov-report=term-missing
behave
```
CI fails if test coverage of `src/` drops below 80%.

## Run with Docker
```
docker build -t booking-system .
docker run -p 5000:5000 booking-system
```

## Deployment
The app is deployed on [Render](https://render.com) from `render.yaml` (Docker, free plan).

- Live URL: _added after the first deploy_
- Every merge to `main` deploys automatically once CI passes.
- Rollback: in the Render dashboard open the service, go to **Events**, and choose **Rollback** on the last good deploy. For a lasting fix, revert the bad commit on `main` with a pull request.
- Bookings are kept in memory, so a restart or redeploy clears them (see US13).

## Team Documents
- [Remaining tasks](docs/project/remaining-tasks.md)
- [Product backlog](docs/project/backlog.md)
- [Team code tasks](docs/project/team-tasks.md)
- [Demo plan](docs/project/demo-script.md)
- [User feedback](docs/project/feedback.md)
- [AI usage log](docs/ai-log.md)
