# Product Backlog

Suggested points and sprint plan (Sprint 0 is setup, so stories start in Sprint 1). US12 and US13 were moved back to the backlog to wait for user feedback. Status reflects the code, not the team's sprint history. Acceptance criteria use Given-When-Then.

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
| US11 | Reject past dates | 2 | 4 | Done |
| US12 | Log in | 8 | Backlog | To Do |
| US13 | Keep bookings after restart | 5 | Backlog | To Do |
| US14 | My bookings | 3 | 3 | Done |
| US15 | Show free slots | 3 | 4 | Done |
| SCRUM-33 | Reservation status badges (from user feedback) | - | 4 | To Do |
| SCRUM-34 | Clear warning on taken slots (from user feedback) | - | 4 | To Do |

## US01 - Browse resources
As a student, I want to see all rooms, lab PCs and hardware kits so that I know what I can book.

Points: 2 | Sprint: 1 | Status: Done

Acceptance criteria:
- Given the system has rooms, lab PCs and hardware kits
- When I open the booking page
- Then I see every resource with its name, category, location and details

## US02 - Filter by category
As a student, I want to filter resources by category so that I find what I need quickly.

Points: 1 | Sprint: 1 | Status: Done

Acceptance criteria:
Scenario 1:
- Given I am on the booking page
- When I choose Room, Lab PC or Hardware Kit in the filter
- Then only resources of that category are shown

Scenario 2:
- Given a category filter is applied
- When I choose All
- Then every resource is shown again

## US03 - Book a resource
As a student, I want to book a resource for a date and time so that it is reserved for me.

Points: 5 | Sprint: 1 | Status: Done

Acceptance criteria:
Scenario 1:
- Given a resource is free on a future date
- When I submit my name, the resource, the date, a start hour, a duration and a purpose
- Then I see a confirmation and the booking appears in the schedule

Scenario 2:
- Given I left my name or the date empty
- When I try to submit the form
- Then the booking is not submitted

## US04 - Prevent double booking
As a student, I want overlapping bookings rejected so that two people never get the same resource.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
Scenario 1:
- Given a resource is booked from 10:00 to 12:00
- When someone books the same resource on the same date from 11:00
- Then the booking is rejected with a clear message

Scenario 2:
- Given a resource is booked from 10:00 to 12:00
- When someone books the same resource from 12:00
- Then the booking is accepted

## US05 - Booking time rules
As a lab admin, I want bookings limited to opening hours and short slots so that resources are used properly.

Points: 2 | Sprint: 2 | Status: Done

Acceptance criteria:
Scenario 1:
- Given I am booking a resource
- When I choose a duration of 1 or 2 hours inside 08:00-20:00
- Then the booking is accepted

Scenario 2:
- Given I am booking a resource
- When the booking would start before 08:00 or end after 20:00
- Then it is rejected with a message

## US06 - Daily limit for students
As a student, I want a 2-hour daily limit so that everyone gets a fair share.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
Scenario 1:
- Given a student already has 2 hours booked on a day
- When they book another hour on that day, on any resource
- Then the booking is rejected with a message

Scenario 2:
- Given a student used their 2 hours today
- When they book on another day
- Then the booking is accepted

Scenario 3:
- Given a TA already has 2 hours booked on a day
- When they book another hour that day
- Then the booking is accepted

## US07 - View daily schedule
As a user, I want to see the bookings of a day so that I can choose a free time.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
Scenario 1:
- Given there are bookings on a date
- When I choose that date
- Then I see that day's bookings sorted by time, each with time, resource, person and purpose

Scenario 2:
- Given there are no bookings on a date
- When I choose that date
- Then I see a message that there are no bookings

## US08 - Cancel my booking
As a student, I want to cancel my booking so that others can use the slot.

Points: 3 | Sprint: 3 | Status: Done

Acceptance criteria:
Scenario 1:
- Given I have a booking
- When I press Cancel
- Then the system asks me to confirm first

Scenario 2:
- Given I confirmed cancelling my booking
- When someone books the same slot
- Then the booking is accepted

Scenario 3:
- Given a booking belongs to another student
- When I try to cancel it
- Then it is rejected and the booking stays

## US09 - Block a slot
As a lab admin, I want to block a slot so that lectures and maintenance are protected.

Points: 3 | Sprint: 2 | Status: Done

Acceptance criteria:
Scenario 1:
- Given I am a Lab Admin
- When I block a free slot
- Then it is marked as blocked in the schedule and nobody can book it

Scenario 2:
- Given I am a student or TA
- When I try to block a slot
- Then it is rejected

Scenario 3:
- Given a slot is already booked
- When a Lab Admin tries to block it
- Then it is rejected with a message

## US10 - Admin cancels any booking
As a lab admin, I want to cancel any booking or block so that I can resolve problems.

Points: 2 | Sprint: 3 | Status: Done

Acceptance criteria:
- Given there is a booking or block made by anyone
- When a Lab Admin cancels it
- Then it is removed and the schedule updates

## US11 - Reject past dates
As a user, I want past dates rejected so that I do not book a time that has passed.

Points: 2 | Sprint: 4 | Status: Done

Acceptance criteria:
Scenario 1:
- Given a date or hour has already passed
- When I try to book or block it
- Then it is rejected with a message

Scenario 2:
- Given it is today and a later hour is free
- When I book that hour
- Then the booking is accepted

## US12 - Log in
As a user, I want to log in so that nobody can act in my name or role.

Points: 8 | Sprint: Backlog | Status: To Do

Acceptance criteria:
Scenario 1:
- Given I have an account
- When I log in with the right password
- Then I am signed in

Scenario 2:
- Given I have an account
- When I log in with a wrong password
- Then I see an error and stay signed out

Scenario 3:
- Given I am signed in
- When I make a booking
- Then the server uses the name and role of my account, not values sent by the browser

Scenario 4:
- Given I am not signed in
- When I try to book
- Then I am asked to log in first

## US13 - Keep bookings after restart
As a user, I want bookings saved so that they are not lost when the server restarts.

Points: 5 | Sprint: Backlog | Status: To Do

Acceptance criteria:
- Given I made a booking
- When the server restarts
- Then my booking is still listed

## US14 - My bookings
As a student, I want a list of my own bookings so that I can keep track of them.

Points: 3 | Sprint: 3 | Status: Done

Acceptance criteria:
Scenario 1:
- Given I have bookings and other people have bookings
- When I open My bookings
- Then I see only my upcoming bookings

Scenario 2:
- Given I am on My bookings
- When I cancel one of them
- Then it is removed from the list

## US15 - Show free slots
As a student, I want to see the free hours of a resource so that I do not have to guess.

Points: 3 | Sprint: 4 | Status: Done

Acceptance criteria:
Scenario 1:
- Given I chose a resource and a date
- When the availability view loads
- Then each hour shows free, booked or blocked

Scenario 2:
- Given I am looking at the availability
- When I book or cancel a slot
- Then the view updates

## SCRUM-33 - Reservation status badges
From user feedback (see `feedback.md`). Epic: Manage my bookings.

As a user, I want to see a clear status badge on each reservation in my dashboard so that I can understand its state at a glance.

Points: - | Sprint: 4 | Status: To Do

Acceptance criteria:
Scenario 1:
- Given I have reservations in my dashboard
- When the dashboard loads
- Then each reservation shows a status badge that matches its current state

Scenario 2:
- Given I cancel or change a reservation
- When the action completes
- Then the badge updates to match

## SCRUM-34 - Clear warning on taken slots
From user feedback (see `feedback.md`). Epic: Book a resource.

As a user, I want a clear warning when I pick or book a time that is already taken so that I know why and can choose another slot.

Points: - | Sprint: 4 | Status: To Do

Acceptance criteria:
Scenario 1:
- Given a time slot is already booked or blocked
- When I try to select or book it
- Then I see a clear warning and the booking is not made

Scenario 2:
- Given I saw the warning
- When I choose a free slot instead
- Then I can book it without typing my details again
