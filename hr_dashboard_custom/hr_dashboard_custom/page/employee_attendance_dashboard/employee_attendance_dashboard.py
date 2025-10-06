import frappe
from datetime import date
from calendar import monthrange

@frappe.whitelist()
def get_summary(month=None, year=None):
    """Return employee attendance summary for given month/year (default: current month)."""

    today = date.today()
    month = int(month or today.month)
    year = int(year or today.year)

    # Get first and last date of the selected month
    start_date = date(year, month, 1)
    end_date = date(year, month, monthrange(year, month)[1])

    employees = frappe.get_all("Employee", fields=["name", "employee_name"])
    data = []

    for emp in employees:
        # Present
        present_days = frappe.db.count("Attendance", {
            "employee": emp.name,
            "status": "Present",
            "attendance_date": ["between", [start_date, end_date]]
        })

        # Leaves
        leave_days = frappe.db.count("Attendance", {
            "employee": emp.name,
            "status": "On Leave",
            "attendance_date": ["between", [start_date, end_date]]
        })

        # Holidays
        holiday_list = frappe.db.get_value("Employee", emp.name, "holiday_list")
        holiday_count = 0
        if holiday_list:
            holidays = frappe.get_all(
                "Holiday",
                filters={
                    "parent": holiday_list,
                    "holiday_date": ["between", [start_date, end_date]]
                },
                fields=["holiday_date"]
            )
            holiday_count = len(holidays)

        total_days = (end_date - start_date).days + 1

        data.append({
            "name": emp.employee_name,
            "working_days": total_days - holiday_count - leave_days,
            "leaves": leave_days,
            "holidays": holiday_count
        })

    return data
