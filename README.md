# Digital Employee Shift Scheduling System

## Overview

A Python-based command-line application for managing employee
work schedules, shift assignments, and attendance.

## Technologies Used

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- Datetime Module

## Features

1. Employee registration
2. Employee listing
3. Shift creation
4. Shift assignment
5. Overlapping shift validation
6. Daily schedule viewing
7. Employee-wise schedule viewing
8. Attendance management
9. Dashboard summary
10. Employee deactivation
11. CSV export

## Project Structure

Day429_Employee_Shift_Scheduling/
- data/
- services/
- exports/
- main.py
- requirements.txt
- .gitignore
- README.md

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate into the project:

    cd Employee_Shift_Scheduling

Create a virtual environment:

    python -m venv venv

Activate it on Windows:

    venv\Scripts\activate

Install dependencies:

    pip install -r requirements.txt

## Run the Project

    python main.py

## Example Workflow

1. Add an employee.
2. Create a morning shift from 09:00 to 17:00.
3. Create an evening shift from 16:00 to 23:00.
4. Assign the employee to the morning shift.
5. Try assigning the same employee to the evening shift
   on the same date.
6. The application rejects the overlapping assignment.
7. Mark attendance for the employee.
8. View the daily schedule.
9. Check the dashboard summary.
10. Export the schedule to CSV.

## Shift Format

Time must use 24-hour format:

- Morning: 09:00 - 17:00
- Evening: 16:00 - 23:00
- Night: 22:00 - 06:00

Overnight shifts are supported.

## Data Storage

Employee details, shifts, and assignments are stored
in separate JSON files inside the data directory.

## Future Improvements

- Web-based Django interface
- MySQL database integration
- Employee login system
- Monthly shift calendar
- Automatic shift rotation
- Leave management integration
- PDF schedule reports
- Email notifications
