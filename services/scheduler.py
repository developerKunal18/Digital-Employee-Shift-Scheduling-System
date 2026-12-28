from datetime import datetime, date
from pathlib import Path
import csv

from services.storage import load_data, save_data, next_id


class ShiftScheduler:

    def __init__(self):
        self.employees = load_data("employees")
        self.shifts = load_data("shifts")
        self.assignments = load_data("assignments")

    def save_all(self):
        save_data("employees", self.employees)
        save_data("shifts", self.shifts)
        save_data("assignments", self.assignments)

    @staticmethod
    def validate_date(value):
        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

    @staticmethod
    def validate_time(value):
        try:
            return datetime.strptime(value, "%H:%M").time()
        except ValueError:
            raise ValueError("Time must be in HH:MM format.")

    def add_employee(self, name, department, phone):
        if not name.strip():
            raise ValueError("Employee name is required.")

        if not department.strip():
            raise ValueError("Department is required.")

        employee = {
            "id": next_id(self.employees),
            "name": name.strip(),
            "department": department.strip(),
            "phone": phone.strip(),
            "active": True
        }

        self.employees.append(employee)
        self.save_all()

        return employee

    def list_employees(self):
        return self.employees

    def get_employee(self, employee_id):
        return next(
            (e for e in self.employees if e["id"] == employee_id),
            None
        )

    def add_shift(self, name, start_time, end_time):
        if not name.strip():
            raise ValueError("Shift name is required.")

        start = self.validate_time(start_time)
        end = self.validate_time(end_time)

        if start == end:
            raise ValueError("Start and end times cannot be the same.")

        shift = {
            "id": next_id(self.shifts),
            "name": name.strip(),
            "start_time": start_time,
            "end_time": end_time
        }

        self.shifts.append(shift)
        self.save_all()

        return shift

    def list_shifts(self):
        return self.shifts

    def get_shift(self, shift_id):
        return next(
            (s for s in self.shifts if s["id"] == shift_id),
            None
        )

    def shift_interval(self, shift, work_date):
        start = datetime.combine(
            work_date,
            self.validate_time(shift["start_time"])
        )

        end = datetime.combine(
            work_date,
            self.validate_time(shift["end_time"])
        )

        # An end time earlier than the start time means
        # that the shift finishes on the following day.
        if end <= start:
            from datetime import timedelta
            end += timedelta(days=1)

        return start, end

    def assign_shift(self, employee_id, shift_id, work_date):
        employee = self.get_employee(employee_id)
        shift = self.get_shift(shift_id)

        if not employee:
            raise ValueError("Employee not found.")

        if not employee["active"]:
            raise ValueError("Cannot assign an inactive employee.")

        if not shift:
            raise ValueError("Shift not found.")

        target_date = self.validate_date(work_date)
        target_start, target_end = self.shift_interval(
            shift, target_date
        )

        for assignment in self.assignments:

            if assignment["employee_id"] != employee_id:
                continue

            existing_shift = self.get_shift(
                assignment["shift_id"]
            )

            if existing_shift is None:
                continue

            existing_date = self.validate_date(
                assignment["work_date"]
            )

            existing_start, existing_end = self.shift_interval(
                existing_shift, existing_date
            )

            if (
                target_start < existing_end
                and target_end > existing_start
            ):
                raise ValueError(
                    "Employee already has an overlapping shift."
                )

        assignment = {
            "id": next_id(self.assignments),
            "employee_id": employee_id,
            "shift_id": shift_id,
            "work_date": work_date,
            "attendance": "Not Marked"
        }

        self.assignments.append(assignment)
        self.save_all()

        return assignment

    def mark_attendance(self, assignment_id, status):
        valid_statuses = ["Present", "Absent", "Late"]

        if status not in valid_statuses:
            raise ValueError("Invalid attendance status.")

        assignment = next(
            (
                a for a in self.assignments
                if a["id"] == assignment_id
            ),
            None
        )

        if not assignment:
            raise ValueError("Assignment not found.")

        assignment["attendance"] = status
        self.save_all()

        return assignment

    def get_daily_schedule(self, work_date):
        target_date = self.validate_date(work_date)

        result = []

        for assignment in self.assignments:

            if assignment["work_date"] != work_date:
                continue

            employee = self.get_employee(
                assignment["employee_id"]
            )

            shift = self.get_shift(
                assignment["shift_id"]
            )

            if employee and shift:
                result.append({
                    "assignment_id": assignment["id"],
                    "employee": employee["name"],
                    "department": employee["department"],
                    "shift": shift["name"],
                    "start_time": shift["start_time"],
                    "end_time": shift["end_time"],
                    "attendance": assignment["attendance"]
                })

        return sorted(
            result,
            key=lambda item: item["start_time"]
        )

    def get_employee_schedule(self, employee_id):
        if not self.get_employee(employee_id):
            raise ValueError("Employee not found.")

        result = []

        for assignment in self.assignments:

            if assignment["employee_id"] != employee_id:
                continue

            shift = self.get_shift(assignment["shift_id"])

            if shift:
                result.append({
                    "assignment_id": assignment["id"],
                    "date": assignment["work_date"],
                    "shift": shift["name"],
                    "start_time": shift["start_time"],
                    "end_time": shift["end_time"],
                    "attendance": assignment["attendance"]
                })

        return sorted(result, key=lambda item: item["date"])

    def get_summary(self):
        summary = {
            "total_employees": len(self.employees),
            "active_employees": sum(
                1 for e in self.employees if e["active"]
            ),
            "total_shifts": len(self.shifts),
            "total_assignments": len(self.assignments),
            "present": 0,
            "absent": 0,
            "late": 0,
            "not_marked": 0
        }

        for assignment in self.assignments:
            status = assignment["attendance"].lower().replace(
                " ", "_"
            )

            if status in summary:
                summary[status] += 1

        return summary

    def deactivate_employee(self, employee_id):
        employee = self.get_employee(employee_id)

        if not employee:
            raise ValueError("Employee not found.")

        employee["active"] = False
        self.save_all()

    def export_csv(self):
        export_dir = Path(__file__).resolve().parent.parent / "exports"
        export_dir.mkdir(exist_ok=True)

        file_path = export_dir / "shift_schedule.csv"

        with file_path.open(
            "w", newline="", encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Assignment ID",
                "Employee",
                "Department",
                "Shift",
                "Date",
                "Start Time",
                "End Time",
                "Attendance"
            ])

            for assignment in self.assignments:

                employee = self.get_employee(
                    assignment["employee_id"]
                )

                shift = self.get_shift(
                    assignment["shift_id"]
                )

                if not employee or not shift:
                    continue

                writer.writerow([
                    assignment["id"],
                    employee["name"],
                    employee["department"],
                    shift["name"],
                    assignment["work_date"],
                    shift["start_time"],
                    shift["end_time"],
                    assignment["attendance"]
                ])

        return file_path
