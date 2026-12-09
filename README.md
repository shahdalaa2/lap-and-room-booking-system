# Lab & Room Booking System

A simple web app for booking project rooms, lab PCs, and hardware kits (like Arduino kits), while preventing double bookings and limiting daily hours per student.

- Live app: **https://booking.elkyoubi.com**
- Jira board: https://dareenwael278.atlassian.net/jira/software/projects/SCRUM/boards/1

## Features
The four MVP epics in Jira, with their stories:

- **Browse resources and availability:** see all rooms, lab PCs and kits (US01), filter by category (US02), view the daily schedule (US07) and the free slots (US15).
- **Book a resource:** book a free slot of 1 or 2 hours (US03). The app rejects double bookings (US04), times outside 08:00-20:00 (US05), more than 2 hours a day for a student (US06) and past times (US11). Clicking a taken slot shows who booked it and when (SCRUM-34, from user feedback).
- **Manage my bookings:** see my upcoming bookings (US14) and cancel one (US08). Each booking shows a Booked or Blocked status badge (SCRUM-33, from user feedback).
- **Admin controls:** a Lab Admin can block a slot for lectures or maintenance (US09) and cancel any booking (US10).

Not built yet (in the backlog): log in (US12) and saving bookings after a restart (US13).

## Project Structure
- `src/` – Flask app (`app.py`) and booking rules (`booking_service.py`)
- `tests/` – unit and API tests (`pytest`)
- `features/` – Gherkin BDD scenarios and steps (`behave`)
- `docs/` – vision, definition of done, and weekly work
- `.github/workflows/ci.yml` – lint, tests, BDD and Docker build on pull requests

## How we work
- `main` is protected: every change goes through a pull request, and the CI check must pass before merging.
- Pull request titles start with the Jira key or story ID (for example `SCRUM-34: ...`).
- Done means the [Definition of Done](docs/project/definition-of-done.md) is met.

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

Bookings are kept in memory, so a restart or redeploy clears them (US13 is in the backlog).

`render.yaml` is kept as a backup option for deploying on [Render](https://render.com) with Docker.

## Team Documents
- [Product vision](docs/project/vision.md)
- [Product backlog](docs/project/backlog.md)
- [Definition of Done](docs/project/definition-of-done.md)
- [Sprint goals](docs/project/sprint-goals.md)
- Sprint reviews: [0](docs/project/sprint-0-review.md), [1](docs/project/sprint-1-review.md), [2](docs/project/sprint-2-review.md), [3](docs/project/sprint-3-review.md), [4](docs/project/sprint-4-review.md)
- Retrospectives: [0](docs/project/retro-0.md), [1](docs/project/retro-1.md), [2](docs/project/retro-2.md), [3](docs/project/retro-3.md), [4](docs/project/retro-4.md)
- User feedback: [summary table](docs/project/feedback.md) and [tester notes](docs/user-feedback.md)
- [AI usage log](docs/ai-log.md)
- [Demo plan](docs/project/demo-script.md)
- [Remaining tasks](docs/project/remaining-tasks.md)
- [Team code tasks](docs/project/team-tasks.md)
