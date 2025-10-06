import frappe
from frappe.utils import get_first_day, get_last_day

@frappe.whitelist()
def get_all_employee_summary(month):
    start_date = get_first_day(month)
    end_date = get_last_day(month)

    employees = frappe.get_all("Employee", fields=["name", "employee_name"])
    summary_list = []

    for emp in employees:
        working_days = frappe.db.count("Attendance", {
            "employee": emp.name,
            "attendance_date": ["between", [start_date, end_date]],
            "status": "Present"
        })

        offs = frappe.db.count("Attendance", {
            "employee": emp.name,
            "attendance_date": ["between", [start_date, end_date]],
            "status": ["in", ["Holiday", "Off"]]
        })

        public_holidays = frappe.db.count("Holiday", {
            "holiday_date": ["between", [start_date, end_date]]
        })

        leaves_taken = frappe.db.count("Leave Application", {
            "employee": emp.name,
            "from_date": ["<=", end_date],
            "to_date": [">=", start_date],
            "status": "Approved"
        })

        leaves_pending = frappe.db.count("Leave Application", {
            "employee": emp.name,
            "from_date": ["<=", end_date],
            "to_date": [">=", start_date],
            "status": "Pending"
        })

        summary_list.append({
            "employee": emp.name,
            "employee_name": emp.employee_name,
            "working_days": working_days,
            "offs": offs,
            "public_holidays": public_holidays,
            "leaves_taken": leaves_taken,
            "leaves_pending": leaves_pending
        })

    return summary_list
