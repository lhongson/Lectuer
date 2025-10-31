import mysql.connector
import hashlib

class Lecturer:
    def __init__(self, user_id):
        self.user_id = user_id
        self.full_name = None

    def login(self, password):
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password",
            database="course_registration"
        )
        cursor = db.cursor()
        cursor.execute("SELECT fullName, passwordHash, role FROM users WHERE userID = %s", (self.user_id,))
        result = cursor.fetchone()
        db.close()

        if result:
            self.full_name, stored_hash, role = result
            input_hash = hashlib.sha256(password.encode()).hexdigest()
            if input_hash == stored_hash and role == "lecturer":
                print(f" Login successful. Welcome {self.full_name}")
                return True
        print(" Login failed.")
        return False

    def view_assigned_courses(self):
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="your_password",
            database="course_registration"
        )
        cursor = db.cursor()
        query = "SELECT courseID, title, credits, capacity FROM courses WHERE lecturerID = %s"
        cursor.execute(query, (self.user_id,))
        results = cursor.fetchall()
        db.close()

        print(f"\n Courses assigned to {self.full_name}:")
        for course in results:
            print(f"- ID: {course[0]}, Title: {course[1]}, Credits: {course[2]}, Capacity: {course[3]}")
