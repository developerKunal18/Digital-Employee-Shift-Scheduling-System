from services.storage import initialize_storage
from services.scheduler import ShiftScheduler


def show_menu():
    print("\n========== EMPLOYEE SHIFT SCHEDULING ==========")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Create Shift")
    print("4. View Shifts")
    print("5. Assign Employee to Shift")
    print("6. View Daily Schedule")
    print("7. View Employee Schedule")
    print("8. Mark Attendance")
    print("9. Dashboard Summary")
    print("10. Deactivate Employee")
    print("11. Export Schedule to CSV")
    print("0. Exit")
    print("===============================================")


def display_employees(scheduler):
    employees = scheduler.list_employees()

    if not employees:
        print("No employees found.")
        return

    print("\nEMPLOYEE LIST")

    for employee in employees:
        status = "Active" if employee["active"] else "Inactive"

        print(
            f"ID: {employee['id']} | "
            f"Name: {employee['name']} | "
            f"Department: {employee['department']} | "
            f"Phone: {employee['phone']} | "
            f"Status: {status}"
        )


def display_shifts(scheduler):
    shifts = scheduler.list_shifts()

    if not shifts:
        print("No shifts created.")
        return

    print("\nSHIFT LIST")

    for shift in shifts:
        print(
            f"ID: {shift['id']} | "
            f"Name: {shift['name']} | "
            f"Time: {shift['start_time']} - "
            f"{shift['end_time']}"
        )


def main():
    initialize_storage()
    scheduler = ShiftScheduler()

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        try:

            if choice == "1":
                name = input("Employee name: ")
                department = input("Department: ")
                phone = input("Phone number: ")

                employee = scheduler.add_employee(
                    name, department, phone
                )

                print(
                    f"Employee added successfully. "
                    f"ID: {employee['id']}"
                )

            elif choice == "2":
                display_employees(scheduler)

            elif choice == "3":
                name = input("Shift name: ")
                start = input("Start time (HH:MM): ")
                end = input("End time (HH:MM): ")

                shift = scheduler.add_shift(name, start, end)

                print(
                    f"Shift created successfully. "
                    f"ID: {shift['id']}"
                )

            elif choice == "4":
                display_shifts(scheduler)

            elif choice == "5":
                display_employees(scheduler)
                display_shifts(scheduler)

                employee_id = int(input("Employee ID: "))
                shift_id = int(input("Shift ID: "))
                work_date = input("Work date (YYYY-MM-DD): ")

                assignment = scheduler.assign_shift(
                    employee_id, shift_id, work_date
                )

                print(
                    f"Shift assigned successfully. "
                    f"Assignment ID: {assignment['id']}"
                )

            elif choice == "6":
                work_date = input("Enter date (YYYY-MM-DD): ")

                schedule = scheduler.get_daily_schedule(work_date)

                if not schedule:
                    print("No schedule found.")
                else:
                    print(f"\nSCHEDULE FOR {work_date}")

                    for item in schedule:
                        print(
                            f"Assignment: {item['assignment_id']} | "
                            f"{item['employee']} | "
                            f"{item['department']} | "
                            f"{item['shift']} | "
                            f"{item['start_time']}-{item['end_time']} | "
                            f"{item['attendance']}"
                        )

            elif choice == "7":
                display_employees(scheduler)

                employee_id = int(input("Employee ID: "))

                schedule = scheduler.get_employee_schedule(
                    employee_id
                )

                if not schedule:
                    print("No assignments found.")
                else:
                    print("\nEMPLOYEE SCHEDULE")

                    for item in schedule:
                        print(
                            f"Assignment: {item['assignment_id']} | "
                            f"Date: {item['date']} | "
                            f"Shift: {item['shift']} | "
                            f"Time: {item['start_time']}-"
                            f"{item['end_time']} | "
                            f"Attendance: {item['attendance']}"
                        )

            elif choice == "8":
                assignment_id = int(
                    input("Assignment ID: ")
                )

                print("1. Present")
                print("2. Absent")
                print("3. Late")

                attendance_choice = input(
                    "Select attendance: "
                ).strip()

                statuses = {
                    "1": "Present",
                    "2": "Absent",
                    "3": "Late"
                }

                if attendance_choice not in statuses:
                    raise ValueError("Invalid attendance selection.")

                scheduler.mark_attendance(
                    assignment_id,
                    statuses[attendance_choice]
                )

                print("Attendance updated successfully.")

            elif choice == "9":
                summary = scheduler.get_summary()

                print("\nDASHBOARD SUMMARY")

                for key, value in summary.items():
                    print(f"{key.replace('_', ' ').title()}: {value}")

            elif choice == "10":
                display_employees(scheduler)

                employee_id = int(
                    input("Employee ID to deactivate: ")
                )

                scheduler.deactivate_employee(employee_id)

                print("Employee deactivated successfully.")

            elif choice == "11":
                file_path = scheduler.export_csv()
                print(f"CSV exported successfully: {file_path}")

            elif choice == "0":
                print("Thank you for using Employee Shift Scheduling.")
                break

            else:
                print("Invalid choice. Please try again.")

        except (ValueError, KeyError) as error:
            print(f"Error: {error}")

        except OSError as error:
            print(f"File operation error: {error}")


if __name__ == "__main__":
    main()
