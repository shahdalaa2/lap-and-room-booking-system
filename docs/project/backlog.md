# Product Backlog

Suggested points and sprint plan (Sprint 0 is setup, so stories start in Sprint 1). Status reflects the code, not the team's sprint history.

| ID | Story | Points | Sprint | Status |
|---|---|---|---|---|
| US01 | Browse resources | 2 | 1 | Done |
| US02 | Filter by category | 1 | 1 | Done |
| US03 | Book a resource | 5 | 1 | Done |
| US04 | Prevent double booking | 3 | 2 | Done |
| US05 | Booking time rules | 2 | 2 | Done |
| US06 | Daily limit for students | 3 | 2 | Done |
| US07 | View daily schedule | 3 | 2 | Done |
| US08 | Cancel my booking | 3 | 3 | Done |
| US09 | Block a slot | 3 | 2 | Done |
| US10 | Admin cancels any booking | 2 | 3 | Done |
| US11 | Reject past dates | 2 | 4 | To Do |
| US12 | Log in | 8 | 4 | To Do |
| US13 | Keep bookings after restart | 5 | 4 | To Do |
| US14 | My bookings | 3 | 3 | Done |
| US15 | Show free slots | 3 | 4 | Done |

## US01 - Browse resources
As a student, I want to see all rooms, lab PCs and hardware kits so that I know what I can book.

Points: 2 | Sprint: 1 | Status: Done

Acceptance criteria:
- The list shows name, category, location and details of every resource
- The list loads when the page opens

## US02 - Filter by category
As a student, I want to filter resources by category so that I find what I need quickly.

Points: 1 | Sprint: 1 | Status: Done

Acceptance criteria:
- I can choose All, Room, Lab PC or Hardware Kit
- Only resources of the chosen category are shown

## US03 - Book a resource
As a student, I want to book a resource for a date and time so that it is reserved for me.

Points: 5 | Sprint: 1 | Status: Done

Acceptance criteria:
- I choose a resource, date, start hour, duration and purpose
- A valid booking shows a confirmation and appears in the schedule
- A missing name or date is not submitted

## US04 - Prevent double booking
As a student, I want overlapping bookings rejected so that two people never get the same resource.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
- An overlapping booking on the same resource and date is rejected with a clear message
- Back-to-back bookings are accepted

## US05 - Booking time rules
As a lab admin, I want bookings limited to opening hours and short slots so that resources are used properly.

Points: 2 | Sprint: 2 | Status: Done

Acceptance criteria:
- A booking lasts 1 or 2 hours
- Bookings outside 08:00-20:00 are rejected with a message

## US06 - Daily limit for students
As a student, I want a 2-hour daily limit so that everyone gets a fair share.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
- A student cannot book more than 2 hours in one day
- The limit applies across all resources and resets each day
- TAs are not limited

## US07 - View daily schedule
As a user, I want to see the bookings of a day so that I can choose a free time.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
- Changing the date shows that day's bookings sorted by time
- Each entry shows time, resource, person and purpose
- An empty day says there are no bookings

## US08 - Cancel my booking
As a student, I want to cancel my booking so that others can use the slot.

Points: 3 | Sprint: 3 | Status: Done

Acceptance criteria:
- The system asks for confirmation
- I cannot cancel another person's booking
- The cancelled slot can be booked again

## US09 - Block a slot
As a lab admin, I want to block a slot so that lectures and maintenance are protected.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
- Only a Lab Admin can block a slot
- A blocked slot is marked in the schedule and cannot be booked
- A slot that is already booked cannot be blocked

## US10 - Admin cancels any booking
As a lab admin, I want to cancel any booking or block so that I can resolve problems.

Points: 2 | Sprint: 3 | Status: Done

Acceptance criteria:
- A Lab Admin can cancel any entry
- The schedule updates after cancelling

## US11 - Reject past dates
As a user, I want past dates rejected so that I do not book a time that has passed.

Points: 2 | Sprint: 4 | Status: To Do

Acceptance criteria:
- A booking or block in the past is rejected with a message
- Today's future hours are still accepted

## US12 - Log in
As a user, I want to log in so that nobody can act in my name or role.

Points: 8 | Sprint: 4 | Status: To Do

Acceptance criteria:
- Valid credentials sign me in; invalid ones show an error
- The server takes name and role from my account, not from the browser
- Booking requires login

## US13 - Keep bookings after restart
As a user, I want bookings saved so that they are not lost when the server restarts.

Points: 5 | Sprint: 4 | Status: To Do

Acceptance criteria:
- Bookings are stored in a database
- They are still listed after a restart

## US14 - My bookings
As a student, I want a list of my own bookings so that I can keep track of them.

Points: 3 | Sprint: 3 | Status: Done

Acceptance criteria:
- The list shows only my upcoming bookings
- I can cancel from the list

## US15 - Show free slots
As a student, I want to see the free hours of a resource so that I do not have to guess.

Points: 3 | Sprint: 4 | Status: Done

Acceptance criteria:
- For a chosen resource and date, each hour shows free, booked or blocked
- The view updates after booking or cancelling
