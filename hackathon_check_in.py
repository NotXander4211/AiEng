workshops = ("Game Design", "AI Chatbots", "Robotics")
registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots",
}
checked_in = set()

MENU = """========== HACKATHON CHECK-IN ==========
1. View Workshops
2. Look Up a Registration
3. Check In a Student
4. View Attendance Report
5. Remove One Check-In
6. Clear All Check-Ins
7. Register a New Student
8. Change a Student's Workshop
9. View Check-Ins for One Workshop
10. Exit"""


def get_student_name():
    while True:
        name = input("Enter student name: ").strip().lower()
        if name:
            return name
        print("Student name cannot be blank.")


def show_workshops(workshop_options):
    for number, workshop in enumerate(workshop_options, start=1):
        print(f"{number}. {workshop}")


def choose_workshop(workshop_options):
    show_workshops(workshop_options)
    while True:
        choice = input("Enter workshop number: ").strip()
        try:
            number = int(choice)
        except ValueError:
            number = 0
        if 1 <= number <= len(workshop_options):
            return workshop_options[number - 1]
        print(f"Enter a workshop number from 1 to {len(workshop_options)}.")


def look_up_registration(student_registrations):
    name = get_student_name()
    if name in student_registrations:
        print(f"Workshop: {student_registrations[name]}")
    else:
        print("Student not found.")


def check_in_student(student_registrations, arrivals):
    name = get_student_name()
    if name not in student_registrations:
        print("Student not found.")
    elif name in arrivals:
        print("This student is already checked in.")
    else:
        arrivals.add(name)
        print(f"{name.title()} is checked in.")


def show_student_names(names):
    for name in sorted(names):
        print(f"- {name.title()}")


def show_workshop_summary(workshop_options, student_registrations, arrivals):
    counts = {
        workshop: {"registered": 0, "checked_in": 0}
        for workshop in workshop_options
    }
    for name, workshop in student_registrations.items():
        counts[workshop]["registered"] += 1
        if name in arrivals:
            counts[workshop]["checked_in"] += 1

    print("========== ATTENDANCE BY WORKSHOP ==========")
    for workshop in workshop_options:
        totals = counts[workshop]
        print(f"{workshop} — {totals['registered']} registered, "
              f"{totals['checked_in']} checked in")


def show_attendance(workshop_options, student_registrations, arrivals):
    waiting = set(student_registrations) - arrivals
    print("========== ATTENDANCE REPORT ==========")
    print(f"Registered students: {len(student_registrations)}")
    print(f"Checked in: {len(arrivals)}")
    print(f"Still waiting for: {len(waiting)}")
    if waiting:
        show_student_names(waiting)
    else:
        print("Everyone is checked in!")
    show_workshop_summary(workshop_options, student_registrations, arrivals)


def remove_check_in(arrivals):
    if arrivals:
        name = arrivals.pop()
        print(f"Removed the check-in for {name.title()}.")
    else:
        print("There are no check-ins to remove.")


def clear_check_ins(arrivals):
    while True:
        answer = input("Clear all check-ins? (yes/no): ").strip().lower()
        if answer == "yes":
            arrivals.clear()
            print("All check-ins have been cleared.")
            return
        if answer == "no":
            print("Reset canceled.")
            return
        print("Please enter yes or no.")


def register_student(workshop_options, student_registrations):
    name = get_student_name()
    if name in student_registrations:
        print("This student is already registered.")
        return
    workshop = choose_workshop(workshop_options)
    student_registrations[name] = workshop
    print(f"{name.title()} is registered for {workshop}.")


def change_workshop(workshop_options, student_registrations):
    name = get_student_name()
    if name not in student_registrations:
        print("Student not found.")
        return
    print(f"Current workshop: {student_registrations[name]}")
    workshop = choose_workshop(workshop_options)
    student_registrations[name] = workshop
    print(f"{name.title()}'s workshop is now {workshop}.")


def show_workshop_check_ins(workshop_options, student_registrations, arrivals):
    workshop = choose_workshop(workshop_options)
    workshop_students = set()
    for name, assigned_workshop in student_registrations.items():
        if assigned_workshop == workshop:
            workshop_students.add(name)
    workshop_arrivals = workshop_students & arrivals

    print(f"========== {workshop.upper()} CHECK-INS ==========")
    print(f"Checked in: {len(workshop_arrivals)}")
    if workshop_arrivals:
        show_student_names(workshop_arrivals)
    else:
        print("Nobody has checked in for this workshop.")


def main(workshop_options, student_registrations, arrivals):
    while True:
        print()
        print(MENU)
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            show_workshops(workshop_options)
        elif choice == "2":
            look_up_registration(student_registrations)
        elif choice == "3":
            check_in_student(student_registrations, arrivals)
        elif choice == "4":
            show_attendance(workshop_options, student_registrations, arrivals)
        elif choice == "5":
            remove_check_in(arrivals)
        elif choice == "6":
            clear_check_ins(arrivals)
        elif choice == "7":
            register_student(workshop_options, student_registrations)
        elif choice == "8":
            change_workshop(workshop_options, student_registrations)
        elif choice == "9":
            show_workshop_check_ins(workshop_options, student_registrations, arrivals)
        elif choice == "10":
            print("Goodbye!")
            return
        else:
            print("Invalid choice. Enter a number from 1 to 10.")


main(workshops, registrations, checked_in)


# Reflection questions
# 1. A tuple keeps the workshop names in a fixed order and prevents accidental
#    changes. A list would be better if workshops could be added or removed.
# 2. Registering adds a new name key with the chosen workshop as its value.
#    Moving a student changes the value for their existing key.
# 3. Option 4 uses set difference to find registered students who haven't
#    checked in. Option 9 uses set intersection to find students who are
#    both registered for the selected workshop and checked in.
# 4. Set .pop() removes and returns an arbitrary element. Checking first avoids
#    a KeyError if the set is empty.
# 5. .clear() empties the check-in set. It does not change registrations, so
#    all registered students are counted as still waiting.
