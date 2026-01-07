# mysql.connector is used to connect python with mysql
import mysql.connector
from mysql.connector import Error

# ------------------ CONNECTION ------------------
def create_connection(host, user, password, database=None):
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=3306
        )
        if conn.is_connected():
            print("Connected to MySQL")
            return conn
    except Error as e:
        print("Connection Error:", e)
    return None


# ------------------ CREATE DATABASE ------------------
def create_database(conn):
    if conn is None:
        print("No connection. Database not created.")
        return

    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS SchoolDB")
    print("Database ready")


# ------------------ CREATE TABLES ------------------
def create_tables(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            age INT,
            grade VARCHAR(10)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Classes (
            class_id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT,
            subject VARCHAR(50),
            score INT,
            FOREIGN KEY (student_id) REFERENCES Students(id)
        )
    """)

    print("Tables ready")


# ------------------ RESET TABLES ------------------
def reset_tables(conn):
    cursor = conn.cursor()
    cursor.execute("SET FOREIGN_KEY_CHECKS=0")
    cursor.execute("TRUNCATE TABLE Classes")
    cursor.execute("TRUNCATE TABLE Students")
    cursor.execute("SET FOREIGN_KEY_CHECKS=1")
    conn.commit()
    print("Tables cleaned")


# ------------------ INSERT DATA ------------------
def insert_data(conn):
    cursor = conn.cursor()

    students = [
        ("pavi", 14, "8th"),
        ("puji", 15, "9th"),
        ("chitti", 13, "7th"),
        ("deepu", 14, "6th"),
    ]

    cursor.executemany(
        "INSERT INTO Students (name, age, grade) VALUES (%s, %s, %s)",
        students
    )

    cursor.execute("SELECT id, name FROM Students")
    student_id = {name: sid for sid, name in cursor.fetchall()}

    classes = [
        (student_id["pavi"], "Math", 85),
        (student_id["puji"], "Science", 90),
        (student_id["chitti"], "Math", 78),
        (student_id["deepu"], "Science", 88)
    ]

    cursor.executemany(
        "INSERT INTO Classes (student_id, subject, score) VALUES (%s, %s, %s)",
        classes
    )

    conn.commit()
    print("Sample data inserted")


# ------------------ DISPLAY DATA ------------------
def display_data(conn):
    cursor = conn.cursor()

    print("\n--- Students ---")
    cursor.execute("SELECT * FROM Students")
    for row in cursor.fetchall():
        print(row)

    print("\n--- Student Scores ---")
    cursor.execute("""
        SELECT s.name, c.subject, c.score
        FROM Students s
        JOIN Classes c ON s.id = c.student_id
    """)
    for row in cursor.fetchall():
        print(row)


# ------------------ UPDATE & DELETE ------------------
def update_and_delete(conn):
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE Students SET grade=%s WHERE name=%s",
        ("9th", "puji")
    )

    cursor.execute("""
        DELETE FROM Classes
        WHERE student_id = (
            SELECT id FROM Students WHERE name=%s
        )
    """, ("pavi",))

    cursor.execute(
        "DELETE FROM Students WHERE name=%s",
        ("pavi",)
    )

    conn.commit()
    print("Update & delete completed")


# ------------------ MAIN ------------------
if __name__ == "__main__":
    print("\n--- PYTHON DBMS PROGRAM STARTED ---\n")

    server = create_connection("Localhost", "root", "yamuna@8739")
    if server:
        create_database(server)
        server.close()

    db = create_connection("Localhost", "root", "yamuna@8739", "SchoolDB")
    if db:
        create_tables(db)
        reset_tables(db)
        insert_data(db)
        display_data(db)
        update_and_delete(db)
        db.close()

    print("\n--- PROGRAM COMPLETED SUCCESSFULLY ---\n")