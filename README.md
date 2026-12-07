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
Live URL: **https://booking.elkyoubi.com**

The app runs on a Linux server (Ubuntu) with gunicorn on port 8095 from `~/apps/booking`, in its own Python environment. It starts again on its own after a server restart (`@reboot` cron entry). Cloudflare serves the domain over HTTPS and forwards requests to port 8095.

Deploy the latest `main`:
```
cd ~/apps/booking && git pull
pkill -u "$USER" -f "gunicorn.*8095"
cd src && nohup ../.venv/bin/gunicorn --workers 1 --bind 0.0.0.0:8095 app:app >> ~/apps/booking/app.log 2>&1 &
```

Rollback: run `git checkout <last-good-commit>` in `~/apps/booking`, then the last two lines above. For a lasting fix, revert the bad commit on `main` with a pull request.

Bookings are kept in memory, so a restart or redeploy clears them (see US13).

`render.yaml` is kept as a backup option for deploying on [Render](https://render.com) with Docker.

## Team Documents
- [Remaining tasks](docs/project/remaining-tasks.md)
- [Product backlog](docs/project/backlog.md)
- [Team code tasks](docs/project/team-tasks.md)
- [Demo plan](docs/project/demo-script.md)
- [User feedback](docs/project/feedback.md)
- [AI usage log](docs/ai-log.md)
