from models import Course, StudentTracker
from storage import StorageManager


def main():
    tracker = StudentTracker()
    storage = StorageManager()
    storage.load_data(tracker)

    while True:
        print("\n=== EduTrack: Academic Resource Planner ===")
        print("1. Add Course & Grade")
        print("2. View All Courses & GPA")
        print("3. Search Course")
        print("4. Save & Exit")

        choice = input("Select an option (1-4): ").strip()

        if choice == '1':
            code = input("Course Code (e.g., CS201): ").strip()
            name = input("Course Name: ").strip()
            try:
                hours = int(input("Credit Hours: "))
            except ValueError:
                print("Credit Hours must be a number.")
                continue
            grade = input("Grade (A+, A, B, etc.): ").strip()
            tracker.add_course(Course(code, name, hours, grade))
            print("Course added successfully!")

        elif choice == '2':
            print("\n--- Enrolled Courses ---")
            for c in tracker.courses:
                print(f"[{c.course_code}] {c.name} | Hours: {c.credit_hours} | Grade: {c.grade}")
            print(f"\nCalculated Cumulative GPA: {tracker.calculate_gpa()}")

        elif choice == '3':
            q = input("Enter search query (code or name): ")
            results = storage.search_courses(tracker, q)
            print(f"\nFound {len(results)} match(es):")
            for r in results:
                print(f"[{r.course_code}] {r.name} - Grade: {r.grade}")

        elif choice == '4':
            storage.save_data(tracker)
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()