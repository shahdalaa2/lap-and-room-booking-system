from datetime import datetime
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional


@dataclass
class Resource:
    id: str
    name: str
    category: str  # 'Room', 'Lab PC', 'Hardware Kit'
    location: str
    specs: str


@dataclass
class Booking:
    id: int
    resource_id: str
    user_name: str
    role: str  # 'Student', 'TA', 'Lab Admin'
    date: str  # YYYY-MM-DD
    start_hour: int  # e.g., 9 for 09:00
    duration: int  # 1 or 2 hours
    purpose: str
    is_blocked: bool = False  # True if blocked by Lab Admin


class BookingService:
    @staticmethod
    def _normalize_user_name(user_name: str) -> str:
        return user_name.strip().casefold()
    MAX_STUDENT_HOURS_PER_DAY = 2

    def __init__(self):
        self.resources: List[Resource] = [
            Resource("R1", "Project Room A101", "Room", "Building A - Floor 1", "Smart Board, 6 Seats"),
            Resource("R2", "Project Room A102", "Room", "Building A - Floor 1", "Whiteboard, 4 Seats"),
            Resource("PC1", "Embedded Lab PC #04", "Lab PC", "Lab 302", "i7, 32GB RAM, MATLAB, Vivado"),
            Resource("PC2", "AI & Vision Workstation #01", "Lab PC", "Lab 305", "RTX 4070, CUDA, Python"),
            Resource("K1", "Arduino Uno R4 Kit #03", "Hardware Kit", "Electronics Store",
                     "Sensors, Breadboard, Jumper Wires"),
            Resource("K2", "Raspberry Pi 5 Dev Kit #01", "Hardware Kit", "Electronics Store",
                     "8GB RAM, Camera Module, Power Supply"),
        ]
        self.bookings: List[Booking] = []
        self._next_id = 1

    def get_catalogue(self, category: Optional[str] = None) -> List[Dict]:
        items = self.resources
        if category and category != "All":
            items = [r for r in items if r.category == category]
        return [asdict(r) for r in items]

    def _has_overlap(self, resource_id: str, date: str, start_hour: int, duration: int) -> bool:
        end_hour = start_hour + duration
        for b in self.bookings:
            if b.resource_id == resource_id and b.date == date:
                b_end = b.start_hour + b.duration
                if start_hour < b_end and end_hour > b.start_hour:
                    return True
        return False

    def get_user_daily_hours(self, user_name: str, date: str) -> int:
        return sum(
            b.duration
            for b in self.bookings
            if (
                self._normalize_user_name(b.user_name)
                == self._normalize_user_name(user_name)
                and b.date == date
                and not b.is_blocked
            )
        )

    @staticmethod
    def _validate_future_slot(date: str, start_hour: int) -> None:
        slot_start = datetime.fromisoformat(date).replace(
            hour=start_hour
        )
        if slot_start < datetime.now():
            raise ValueError("Cannot select a past time slot.")

    def create_booking(
        self,
        resource_id: str,
        user_name: str,
        role: str,
        date: str,
        start_hour: int,
        duration: int,
        purpose: str = "Study / Project",
    ) -> Booking:
        if role not in ("Student", "TA", "Lab Admin"):
            raise ValueError("Unknown role")

        if not any(r.id == resource_id for r in self.resources):
            raise ValueError("Resource not found.")

        if duration < 1 or duration > 2:
            raise ValueError("Duration must be 1 or 2 hours.")

        if start_hour < 8 or (start_hour + duration) > 20:
            raise ValueError("Bookings are allowed between 08:00 and 20:00 only.")

        self._validate_future_slot(date, start_hour)

        if self._has_overlap(resource_id, date, start_hour, duration):
            raise ValueError("Time slot conflict: resource is already booked or blocked.")

        if role == "Student":
            current_hours = self.get_user_daily_hours(user_name, date)
            if current_hours + duration > self.MAX_STUDENT_HOURS_PER_DAY:
                raise ValueError("Daily limit exceeded: students can book at most 2 hours per day.")

        booking = Booking(
            id=self._next_id,
            resource_id=resource_id,
            user_name=user_name,
            role=role,
            date=date,
            start_hour=start_hour,
            duration=duration,
            purpose=purpose,
            is_blocked=False,
        )
        self.bookings.append(booking)
        self._next_id += 1
        return booking

    def block_slot(
        self,
        resource_id: str,
        admin_name: str,
        role: str,
        date: str,
        start_hour: int,
        duration: int,
        reason: str = "Lecture / Maintenance",
    ) -> Booking:
        if role != "Lab Admin":
            raise PermissionError("Only Lab Admin can block time slots.")
        if duration < 1:
            raise ValueError("Duration must be at least 1 hour.")
        if start_hour < 8 or (start_hour + duration) > 20:
            raise ValueError("Slot must be within operating hours 08:00-20:00.")

        if not any(r.id == resource_id for r in self.resources):
            raise ValueError("Resource not found.")

        self._validate_future_slot(date, start_hour)

        if self._has_overlap(resource_id, date, start_hour, duration):
            raise ValueError("Cannot block slot: resource already has an active booking or block.")

        block = Booking(
            id=self._next_id,
            resource_id=resource_id,
            user_name=admin_name,
            role=role,
            date=date,
            start_hour=start_hour,
            duration=duration,
            purpose=reason,
            is_blocked=True,
        )
        self.bookings.append(block)
        self._next_id += 1
        return block

    def cancel_booking(self, booking_id: int, user_name: str, role: str) -> bool:
        for i, b in enumerate(self.bookings):
            if b.id == booking_id:
                if (
                    role != "Lab Admin"
                    and self._normalize_user_name(b.user_name)
                    != self._normalize_user_name(user_name)
                ):
                    raise PermissionError("You can only cancel your own bookings.")
                self.bookings.pop(i)
                return True
        raise ValueError("Booking not found.")

    def list_user_bookings(self, user_name: str, from_date: str) -> List[Dict]:
        mine = [
            b for b in self.bookings
            if self._normalize_user_name(b.user_name) == self._normalize_user_name(user_name)
            and b.date >= from_date
        ]
        mine.sort(key=lambda b: (b.date, b.start_hour))
        return [asdict(b) for b in mine]

    def list_bookings(self, date: Optional[str] = None) -> List[Dict]:
        result = self.bookings
        if date:
            result = [b for b in result if b.date == date]
        return [asdict(b) for b in result]
