# Lab & Room Booking System:
A simple web app for booking project rooms, lab PCs, and hardware kits (like Arduino kits), while preventing double bookings and limiting daily hours per student.
## What We Did So Far
Shahd uploaded the main files to start the project:
- `app.py` and `booking_service.py` (main app and booking logic)
- `requirements.txt` (needed Python libraries)
- `vision.md` and `definition-of-done.md` (project idea and team rules)
- `README.md` (setup, run, and test guide)

## What Is Still Left for the Team
Here is what still needs to be done by the team:
- **Organize folders:** Move `app.py` and `booking_service.py` into `src/`, move `vision.md` and `definition-of-done.md` into `docs/project/`, and remove the extra `lap-and-room-booking-system-complete/docs...` folder.
- **Unit tests:** Add tests in `tests/` to check the main rules (no overlapping times for the same room/item, and max 2 hours per student per day).
- **BDD scenarios:** Add Gherkin feature files and steps in `features/` with at least 5 passing scenarios.
- **CI/CD and hosting:** Set up GitHub Actions in `.github/workflows/ci.yml` to run tests and code checks on pull requests, and run the app with Docker or put it on a free host.
- **Agile & Jira:** Make sure every team member has merged pull requests and tests, rotate PO and SM at the start of Sprint 3, keep Jira up to date (at least 15 stories with points and acceptance criteria, 5 Sprints with goals/reviews/retros, and burndown or velocity), and add the instructor and TA to GitHub and Jira.
- **User feedback, release & demo:** Add feedback from at least 3 real users in `feedback.md` and update the backlog/app based on it, add tag `v1.0`, and get ready for the final demo (10-minute demo + 5-minute Q&A where everyone speaks) plus peer evaluation forms.

## How to Install and Run
1. Download the project and open the folder:
   ```
     git clone [https://github.com/shahdalaa2/lap-and-room-booking-system.git](https://github.com/shahdalaa2/lap-and-room-booking-system.git)
```
```
2. Install the required libraries:
```
pip install -r requirements.txt
```
3.Start the app:
```
python app.py
```
(If app.py is inside src/, run python src/app.py.)
Open the link shown in the terminal (usually http://127.0.0.1:5000) in your browser.
   
