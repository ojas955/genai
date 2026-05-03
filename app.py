import json
import os
from datetime import datetime
from flask import Flask, request, jsonify

app = Flask(__name__)

DATA_FILE = "courses.json"
VALID_STATUSES = {"Not Started", "In Progress", "Completed"}


def load_courses():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return []


def save_courses(courses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(courses, file, indent=2)


def validate_course_payload(payload, require_all=True):
    required_fields = ["name", "description", "target_date", "status"]
    if require_all:
        for field in required_fields:
            if field not in payload or not payload[field]:
                return f"Missing required field: {field}"

    if "status" in payload and payload["status"] not in VALID_STATUSES:
        return "Invalid status value"

    if "target_date" in payload:
        try:
            datetime.strptime(payload["target_date"], "%Y-%m-%d")
        except ValueError:
            return "Invalid target_date format"

    return None


@app.route("/api/courses", methods=["POST"])
def add_course():
    payload = request.get_json(silent=True) or {}
    error = validate_course_payload(payload, require_all=True)
    if error:
        return jsonify({"success": False, "error": error}), 400

    courses = load_courses()
    new_id = max([course["id"] for course in courses], default=0) + 1
    new_course = {
        "id": new_id,
        "name": payload["name"],
        "description": payload["description"],
        "target_date": payload["target_date"],
        "status": payload["status"],
        "created_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S"),
    }
    courses.append(new_course)
    save_courses(courses)

    return jsonify({"success": True, "message": "Course added successfully", "course": new_course}), 201


@app.route("/api/courses", methods=["GET"])
def get_courses():
    courses = load_courses()
    return jsonify({"success": True, "count": len(courses), "courses": courses}), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = load_courses()
    course = next((item for item in courses if item["id"] == course_id), None)
    if not course:
        return jsonify({"success": False, "error": "Course not found"}), 404
    return jsonify({"success": True, "course": course}), 200


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    payload = request.get_json(silent=True) or {}
    error = validate_course_payload(payload, require_all=False)
    if error:
        return jsonify({"success": False, "error": error}), 400

    courses = load_courses()
    course = next((item for item in courses if item["id"] == course_id), None)
    if not course:
        return jsonify({"success": False, "error": "Course not found"}), 404

    for key in ["name", "description", "target_date", "status"]:
        if key in payload and payload[key]:
            course[key] = payload[key]

    save_courses(courses)
    return jsonify({"success": True, "message": "Course updated successfully", "course": course}), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = load_courses()
    course = next((item for item in courses if item["id"] == course_id), None)
    if not course:
        return jsonify({"success": False, "error": "Course not found"}), 404

    courses = [item for item in courses if item["id"] != course_id]
    save_courses(courses)
    return jsonify({"success": True, "message": "Course deleted successfully"}), 200


if __name__ == "__main__":
    if not os.path.exists(DATA_FILE):
        save_courses([])
    print("CodeCraftHub API is starting...")
    print(f"Data will be stored in: {os.path.abspath(DATA_FILE)}")
    print("API will be available at: http://localhost:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)
