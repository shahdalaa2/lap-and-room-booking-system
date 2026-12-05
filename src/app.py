import os

from flask import Flask, render_template, request, jsonify
from booking_service import BookingService

app = Flask(__name__)
service = BookingService()

service.create_booking("R1", "Shahd Alaa", "Student", "2026-12-04", 9, 1, "Agile Sprint Planning")
service.block_slot("PC1", "Dr. Cherry (Admin)", "Lab Admin", "2026-12-04", 12, 2, "SET 312 Lab Lecture")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/resources", methods=["GET"])
def get_resources():
    category = request.args.get("category", "All")
    return jsonify(service.get_catalogue(category))


@app.route("/api/bookings", methods=["GET"])
def get_bookings():
    date = request.args.get("date")
    return jsonify(service.list_bookings(date))


@app.route("/api/bookings", methods=["POST"])
def create_booking():
    data = request.get_json()
    try:
        if data.get("is_blocked"):
            booking = service.block_slot(
                resource_id=data["resource_id"],
                admin_name=data["user_name"],
                role=data["role"],
                date=data["date"],
                start_hour=int(data["start_hour"]),
                duration=int(data["duration"]),
                reason=data.get("purpose", "Lecture / Maintenance"),
            )
        else:
            booking = service.create_booking(
                resource_id=data["resource_id"],
                user_name=data["user_name"],
                role=data["role"],
                date=data["date"],
                start_hour=int(data["start_hour"]),
                duration=int(data["duration"]),
                purpose=data.get("purpose", "Study Session"),
            )
        return jsonify({"status": "success", "booking": booking.__dict__}), 201
    except (ValueError, PermissionError) as e:
        return jsonify({"status": "error", "message": str(e)}), 400


@app.route("/api/bookings/<int:booking_id>", methods=["DELETE"])
def cancel_booking(booking_id):
    user_name = request.args.get("user_name", "")
    role = request.args.get("role", "Student")
    try:
        service.cancel_booking(booking_id, user_name, role)
        return jsonify({"status": "success"})
    except (ValueError, PermissionError) as e:
        return jsonify({"status": "error", "message": str(e)}), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=os.getenv("FLASK_DEBUG") == "1")
