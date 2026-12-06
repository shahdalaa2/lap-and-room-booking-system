from datetime import datetime
from unittest.mock import patch

import pytest

from booking_service import BookingService

DATE = "2026-12-10"


@pytest.fixture(autouse=True)
def fixed_clock():
    with patch("booking_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = datetime(2026, 12, 6, 12)
        mock_datetime.fromisoformat.side_effect = datetime.fromisoformat
        yield


@pytest.fixture
def service():
    return BookingService()


# --- Catalogue ---

def test_catalogue_returns_all_resources(service):
    assert len(service.get_catalogue()) == 6


def test_catalogue_filters_by_category(service):
    rooms = service.get_catalogue("Room")
    assert len(rooms) == 2
    assert all(r["category"] == "Room" for r in rooms)


# --- Creating bookings ---

def test_valid_booking_is_created(service):
    booking = service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    assert booking.id == 1
    assert booking.is_blocked is False
    assert len(service.list_bookings(DATE)) == 1


def test_unknown_resource_is_rejected(service):
    with pytest.raises(ValueError, match="Resource not found"):
        service.create_booking("XX", "Ali", "Student", DATE, 10, 1)


@pytest.mark.parametrize("duration", [0, 3])
def test_invalid_duration_is_rejected(service, duration):
    with pytest.raises(ValueError, match="Duration"):
        service.create_booking("R1", "Ali", "Student", DATE, 10, duration)


@pytest.mark.parametrize("start_hour, duration", [(7, 1), (19, 2), (20, 1)])
def test_booking_outside_opening_hours_is_rejected(service, start_hour, duration):
    with pytest.raises(ValueError, match="08:00 and 20:00"):
        service.create_booking("R1", "Ali", "Student", DATE, start_hour, duration)


# --- Overlap rule ---

def test_overlapping_booking_on_same_resource_is_rejected(service):
    service.create_booking("R1", "Ali", "Student", DATE, 10, 2)
    with pytest.raises(ValueError, match="conflict"):
        service.create_booking("R1", "Mona", "Student", DATE, 11, 1)


def test_back_to_back_bookings_are_allowed(service):
    service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    service.create_booking("R1", "Mona", "Student", DATE, 11, 1)
    assert len(service.list_bookings(DATE)) == 2


def test_same_time_on_different_resource_is_allowed(service):
    service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    service.create_booking("R2", "Mona", "Student", DATE, 10, 1)
    assert len(service.list_bookings(DATE)) == 2


def test_same_time_on_different_date_is_allowed(service):
    service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    service.create_booking("R1", "Mona", "Student", "2026-12-11", 10, 1)
    assert len(service.list_bookings()) == 2


def test_booking_over_blocked_slot_is_rejected(service):
    service.block_slot("PC1", "Admin", "Lab Admin", DATE, 12, 2)
    with pytest.raises(ValueError, match="conflict"):
        service.create_booking("PC1", "Ali", "Student", DATE, 13, 1)


# --- Daily limit rule ---

def test_student_can_book_up_to_two_hours_per_day(service):
    service.create_booking("R1", "Ali", "Student", DATE, 9, 1)
    service.create_booking("R2", "Ali", "Student", DATE, 14, 1)
    assert service.get_user_daily_hours("Ali", DATE) == 2


def test_student_exceeding_two_hours_per_day_is_rejected(service):
    service.create_booking("R1", "Ali", "Student", DATE, 9, 2)
    with pytest.raises(ValueError, match="Daily limit"):
        service.create_booking("R2", "Ali", "Student", DATE, 14, 1)


def test_daily_limit_resets_on_another_day(service):
    service.create_booking("R1", "Ali", "Student", DATE, 9, 2)
    service.create_booking("R1", "Ali", "Student", "2026-12-11", 9, 2)
    assert service.get_user_daily_hours("Ali", "2026-12-11") == 2


def test_ta_is_not_limited_to_two_hours(service):
    service.create_booking("R1", "Sara", "TA", DATE, 9, 2)
    service.create_booking("R2", "Sara", "TA", DATE, 14, 2)
    assert service.get_user_daily_hours("Sara", DATE) == 4


# --- Blocking slots ---

def test_lab_admin_can_block_slot(service):
    block = service.block_slot("PC1", "Admin", "Lab Admin", DATE, 12, 2, "Lecture")
    assert block.is_blocked is True


@pytest.mark.parametrize("role", ["Student", "TA"])
def test_non_admin_cannot_block_slot(service, role):
    with pytest.raises(PermissionError):
        service.block_slot("PC1", "Ali", role, DATE, 12, 2)


def test_cannot_block_slot_that_is_already_booked(service):
    service.create_booking("PC1", "Ali", "Student", DATE, 12, 1)
    with pytest.raises(ValueError, match="Cannot block"):
        service.block_slot("PC1", "Admin", "Lab Admin", DATE, 12, 2)


# --- Cancelling ---

def test_student_can_cancel_own_booking(service):
    booking = service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    assert service.cancel_booking(booking.id, "Ali", "Student") is True
    assert service.list_bookings() == []


def test_student_cannot_cancel_someone_elses_booking(service):
    booking = service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    with pytest.raises(PermissionError):
        service.cancel_booking(booking.id, "Mona", "Student")


def test_lab_admin_can_cancel_any_booking(service):
    booking = service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    assert service.cancel_booking(booking.id, "Admin", "Lab Admin") is True


def test_cancelling_unknown_booking_is_rejected(service):
    with pytest.raises(ValueError, match="not found"):
        service.cancel_booking(999, "Ali", "Student")


def test_cancelled_slot_can_be_booked_again(service):
    booking = service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    service.cancel_booking(booking.id, "Ali", "Student")
    service.create_booking("R1", "Mona", "Student", DATE, 10, 1)
    assert len(service.list_bookings(DATE)) == 1


# --- My bookings (US14) ---

def test_user_sees_only_their_own_bookings(service):
    service.create_booking("R1", "Ali", "Student", DATE, 10, 1)
    service.create_booking("R2", "Mona", "Student", DATE, 10, 1)
    mine = service.list_user_bookings("Ali", from_date=DATE)
    assert [b["user_name"] for b in mine] == ["Ali"]


def test_my_bookings_skips_past_ones_and_sorts_by_time(service):
    with patch("booking_service.datetime") as mock_datetime:
        from datetime import datetime

        mock_datetime.now.return_value = datetime(2026, 11, 30)
        mock_datetime.fromisoformat.side_effect = datetime.fromisoformat

        service.create_booking("R1", "Ali", "Student", "2026-12-12", 9, 1)
        service.create_booking("R1", "Ali", "Student", "2026-12-01", 9, 1)
        service.create_booking("R1", "Ali", "Student", DATE, 14, 1)

    mine = service.list_user_bookings("Ali", from_date=DATE)
    assert [b["date"] for b in mine] == [DATE, "2026-12-12"]


@pytest.mark.parametrize("invalid_role", ["student", "Guest", "Admin", "", "Lecturer"])
def test_create_booking_rejects_unknown_role(service, invalid_role):
    with pytest.raises(ValueError, match="Unknown role"):
        service.create_booking("R1", "Sara", invalid_role, "2026-12-10", 9, 1)


def test_create_booking_accepts_valid_roles(service):
    b1 = service.create_booking("R1", "Sara", "Student", "2026-12-10", 9, 1)
    b2 = service.create_booking("R1", "Omar", "TA", "2026-12-10", 10, 1)
    b3 = service.create_booking("R1", "Mona", "Lab Admin", "2026-12-10", 11, 1)

    assert b1.role == "Student"
    assert b2.role == "TA"
    assert b3.role == "Lab Admin"


def test_daily_limit_treats_different_name_cases_as_same_user(service):
    service.create_booking("R1", "Ali", "Student", DATE, 9, 2)

    with pytest.raises(ValueError, match="Daily limit"):
        service.create_booking("R2", "ali ", "Student", DATE, 14, 1)


def test_student_can_cancel_booking_with_different_name_case(service):
    booking = service.create_booking("R1", "Ali", "Student", DATE, 10, 1)

    assert service.cancel_booking(booking.id, "ali ", "Student") is True


def test_my_bookings_matches_different_name_cases(service):
    service.create_booking("R1", "Ali", "Student", DATE, 10, 1)

    mine = service.list_user_bookings("ali ", from_date=DATE)

    assert len(mine) == 1


def test_block_slot_rejects_short_duration_and_outside_operating_hours(service):
    with pytest.raises(ValueError):
        service.block_slot("R1", "Admin", "Lab Admin", DATE, 10, 0)

    with pytest.raises(ValueError):
        service.block_slot("R1", "Admin", "Lab Admin", DATE, 7, 1)

    with pytest.raises(ValueError):
        service.block_slot("R1", "Admin", "Lab Admin", DATE, 19, 2)

    blocked = service.block_slot("R1", "Admin", "Lab Admin", DATE, 9, 3)
    assert blocked is not None

# --- US11: Reject past time slots ---


def test_booking_in_past_is_rejected(service):
    with pytest.raises(ValueError, match="past"):
        service.create_booking(
            "R1", "Ali", "Student", "2000-01-01", 10, 1
        )


def test_blocking_in_past_is_rejected(service):
    with pytest.raises(ValueError, match="past"):
        service.block_slot(
            "R1", "Admin", "Lab Admin", "2000-01-01", 10, 1
        )


@pytest.mark.parametrize("operation", ["booking", "block"])
@pytest.mark.parametrize("hour, rejected", [(9, True), (15, False)])
def test_today_time_slots(service, operation, hour, rejected):
    from datetime import datetime

    with patch("booking_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = datetime(2026, 12, 6, 12)
        mock_datetime.fromisoformat.side_effect = datetime.fromisoformat

        if operation == "booking":
            action = service.create_booking
            role = "Student"
        else:
            action = service.block_slot
            role = "Lab Admin"

        if rejected:
            with pytest.raises(ValueError, match="past"):
                action("R1", "Ali", role, "2026-12-06", hour, 1)
        else:
            result = action("R1", "Ali", role, "2026-12-06", hour, 1)
            assert result.start_hour == hour
