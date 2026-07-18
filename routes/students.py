from flask import Blueprint, jsonify, request
from db import get_db
import sqlite3

students_bp = Blueprint("students", __name__)

@students_bp.route("/", methods=["GET"])
def get_students():
    conn = get_db()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return jsonify([dict(row) for row in students]), 200

@students_bp.route("/<int:student_id>", methods=["GET"])
def get_student(student_id):
    conn = get_db()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    conn.close()
    if student:
        return jsonify(dict(student)), 200
    return jsonify({"error": "Student not found"}), 404

@students_bp.route("/", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "JSON body is required"}), 400
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify({"error": "Name and email are required"}), 400
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name, email) VALUES (?, ?)", (name, email))
        conn.commit()
        student_id = cursor.lastrowid
        conn.close()
        return jsonify({"message": "Student created", "id": student_id}), 201
    except sqlite3.IntegrityError as e:
        conn.close()
        return jsonify({"error": "Email already exists"}), 409
    except Exception as e:
        if conn:
            conn.close()
        return jsonify({"error": f"Failed to create student: {str(e)}"}), 500

@students_bp.route("/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "JSON body is required"}), 400
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify({"error": "Name and email are required"}), 400
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name = ?, email = ? WHERE id = ?", (name, email, student_id))
    conn.commit()
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Student not found"}), 404
    conn.close()
    return jsonify({"message": "Student updated"}), 200

@students_bp.route("/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Student not found"}), 404
    conn.close()
    return jsonify({"message": "Student deleted"}), 200