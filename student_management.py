import csv
import json
import os

CSV_FILE = "students.csv"
JSON_FILE = "students.json"
FIELDS = ["id", "name", "age", "course", "marks"]


# ---------- File handling ----------

def load_csv(path=CSV_FILE):
    """Read student records from a CSV file and return them as a list of dicts."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except OSError as e:
        print(f"Could not read {path}: {e}")
        return []


def save_csv(records, path=CSV_FILE):
    """Write all records to the CSV file."""
    try:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(records)
    except OSError as e:
        print(f"Could not write {path}: {e}")


def export_json(records, path=JSON_FILE):
    """Export all records to a JSON file."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=4)
    print(f"Exported {len(records)} records to {path}")


def load_json(path=JSON_FILE):
    """Load records from a JSON file, handling a missing or corrupted file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("JSON file is corrupted, starting with an empty list.")
        return []


# ---------- Input helpers ----------

def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


def next_id(records):
    return max((int(r["id"]) for r in records), default=0) + 1


def find_by_id(records, sid):
    return next((r for r in records if r["id"] == sid), None)


# ---------- CRUD operations ----------

def add_student(records):
    name = input("Name: ").strip()
    age = read_int("Age: ")
    course = input("Course: ").strip()
    marks = read_float("Marks: ")
    records.append({
        "id": str(next_id(records)),
        "name": name,
        "age": str(age),
        "course": course,
        "marks": str(marks),
    })
    print("Student added.")


def view_students(records):
    if not records:
        print("No records found.")
        return
    print(f"\n{'ID':<5}{'Name':<20}{'Age':<6}{'Course':<15}{'Marks':<6}")
    print("-" * 52)
    for r in records:
        print(f"{r['id']:<5}{r['name']:<20}{r['age']:<6}{r['course']:<15}{r['marks']:<6}")


def update_student(records):
    sid = input("Student ID to update: ").strip()
    student = find_by_id(records, sid)
    if student is None:
        print("Student not found.")
        return
    student["name"] = input(f"New name [{student['name']}]: ").strip() or student["name"]
    student["course"] = input(f"New course [{student['course']}]: ").strip() or student["course"]
    student["marks"] = str(read_float(f"New marks [{student['marks']}]: "))
    print("Student updated.")


def delete_student(records):
    sid = input("Student ID to delete: ").strip()
    student = find_by_id(records, sid)
    if student is None:
        print("Student not found.")
        return
    records.remove(student)
    print("Student deleted.")


def search_students(records):
    keyword = input("Search name or course: ").strip().lower()
    matches = [r for r in records
               if keyword in r["name"].lower() or keyword in r["course"].lower()]
    view_students(matches)


def top_students(records, n=3):
    ranked = sorted(records, key=lambda r: float(r["marks"]), reverse=True)
    view_students(ranked[:n])


# ---------- Main menu ----------

def main():
    records = load_csv()
    while True:
        print("\n1. Add  2. View  3. Update  4. Delete")
        print("5. Search  6. Top 3 by marks  7. Export to JSON  0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                add_student(records)
            elif choice == "2":
                view_students(records)
            elif choice == "3":
                update_student(records)
            elif choice == "4":
                delete_student(records)
            elif choice == "5":
                search_students(records)
            elif choice == "6":
                top_students(records)
            elif choice == "7":
                export_json(records)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option.")
        except Exception as e:
            print(f"Something went wrong: {e}")
        finally:
            save_csv(records)  # saves after every action, even if an error occurred


if __name__ == "__main__":
    main()
