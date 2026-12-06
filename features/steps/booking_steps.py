from datetime import date, timedelta
from behave import given, when, then

from booking_service import BookingService


def _attempt(context, action):
    context.result = None
    context.error = None
    try:
        context.result = action()
    except (ValueError, PermissionError) as e:
        context.error = e


@given("the booking system is running")
def step_system_running(context):
    context.service = BookingService()


@given("the date is tomorrow")
def step_set_date(context):
    context.date = (date.today() + timedelta(days=1)).isoformat()


@given('"{user}" with role "{role}" has booked "{resource}" at {start:d} for {duration:d} hour')
@given('"{user}" with role "{role}" has booked "{resource}" at {start:d} for {duration:d} hours')
def step_existing_booking(context, user, role, resource, start, duration):
    context.last_booking = context.service.create_booking(
        resource, user, role, context.date, start, duration
    )


@given('"{user}" with role "{role}" has blocked "{resource}" at {start:d} for {duration:d} hours')
def step_existing_block(context, user, role, resource, start, duration):
    context.service.block_slot(resource, user, role, context.date, start, duration)


@when('"{user}" with role "{role}" books "{resource}" at {start:d} for {duration:d} hour')
@when('"{user}" with role "{role}" books "{resource}" at {start:d} for {duration:d} hours')
def step_book(context, user, role, resource, start, duration):
    _attempt(context, lambda: context.service.create_booking(
        resource, user, role, context.date, start, duration
    ))


@when('"{user}" with role "{role}" blocks "{resource}" at {start:d} for {duration:d} hours')
def step_block(context, user, role, resource, start, duration):
    _attempt(context, lambda: context.service.block_slot(
        resource, user, role, context.date, start, duration
    ))


@when('"{user}" with role "{role}" cancels that booking')
def step_cancel(context, user, role):
    _attempt(context, lambda: context.service.cancel_booking(
        context.last_booking.id, user, role
    ))


@then("the booking is accepted")
def step_accepted(context):
    assert context.error is None, f"Expected success but got: {context.error}"
    assert context.result is not None


@then('the booking is rejected with "{message}"')
def step_rejected(context, message):
    assert isinstance(context.error, ValueError), f"Expected ValueError, got: {context.error!r}"
    assert message in str(context.error)


@then('the action is denied with "{message}"')
def step_denied(context, message):
    assert isinstance(context.error, PermissionError), f"Expected PermissionError, got: {context.error!r}"
    assert message in str(context.error)


@then('"{resource}" has {count:d} booking on that date')
@then('"{resource}" has {count:d} bookings on that date')
def step_count(context, resource, count):
    bookings = [b for b in context.service.list_bookings(context.date) if b["resource_id"] == resource]
    assert len(bookings) == count
