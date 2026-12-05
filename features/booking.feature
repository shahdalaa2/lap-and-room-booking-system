Feature: Booking lab and room resources
  As a student, TA, or lab admin
  I want the system to enforce fair booking rules
  So that resources are never double-booked and are shared fairly

  Background:
    Given the booking system is running
    And the date is "2026-12-10"

  Scenario: Student books a free room
    When "Ali" with role "Student" books "R1" at 10 for 1 hour
    Then the booking is accepted
    And "R1" has 1 booking on that date

  Scenario: Double booking the same resource is prevented
    Given "Ali" with role "Student" has booked "R1" at 10 for 2 hours
    When "Mona" with role "Student" books "R1" at 11 for 1 hour
    Then the booking is rejected with "Time slot conflict"

  Scenario: Back-to-back bookings are allowed
    Given "Ali" with role "Student" has booked "R1" at 10 for 1 hour
    When "Mona" with role "Student" books "R1" at 11 for 1 hour
    Then the booking is accepted

  Scenario: Student cannot exceed 2 hours per day
    Given "Ali" with role "Student" has booked "R1" at 9 for 2 hours
    When "Ali" with role "Student" books "R2" at 14 for 1 hour
    Then the booking is rejected with "Daily limit exceeded"

  Scenario: TA is not limited to 2 hours per day
    Given "Sara" with role "TA" has booked "R1" at 9 for 2 hours
    When "Sara" with role "TA" books "R2" at 14 for 2 hours
    Then the booking is accepted

  Scenario: Lab admin blocks a slot and students cannot book it
    Given "Dr. Cherry" with role "Lab Admin" has blocked "PC1" at 12 for 2 hours
    When "Ali" with role "Student" books "PC1" at 13 for 1 hour
    Then the booking is rejected with "Time slot conflict"

  Scenario: Student cannot block a slot
    When "Ali" with role "Student" blocks "PC1" at 12 for 2 hours
    Then the action is denied with "Only Lab Admin"

  Scenario: Bookings outside opening hours are rejected
    When "Ali" with role "Student" books "R1" at 19 for 2 hours
    Then the booking is rejected with "between 08:00 and 20:00"

  Scenario: Student cannot cancel someone else's booking
    Given "Ali" with role "Student" has booked "R1" at 10 for 1 hour
    When "Mona" with role "Student" cancels that booking
    Then the action is denied with "only cancel your own"
