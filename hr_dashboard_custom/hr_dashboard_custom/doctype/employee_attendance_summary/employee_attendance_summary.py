import frappe
from frappe.utils import get_first_day, get_last_day

@frappe.whitelist()
def calculate_summary(employee, month):
    """
    Calculate attendance summary for a given employee and month
    """
    start_date = get_first_day(month)
    end_date = get_last_day(month)

    # Working Days (attendance marked as Present)
    working_days = frappe.db.count("Attendance", {
        "employee": employee,
        "attendance_date": ["between", [start_date, end_date]],
        "status": "Present"
    })

    # Offs (attendance marked as Holiday or Off)
    offs = frappe.db.count("Attendance", {
        "employee": employee,
        "attendance_date": ["between", [start_date, end_date]],
        "status": ["in", ["Holiday", "Off"]]
    })

    # Public Holidays from Holiday List
    public_holidays = frappe.db.count("Holiday", {
        "holiday_date": ["between", [start_date, end_date]]
    })

    # Leaves Taken (approved leaves)
    leaves_taken = frappe.db.count("Leave Application", {
        "employee": employee,
        "from_date": ["<=", end_date],
        "to_date": [">=", start_date],
        "status": "Approved"
    })

    # Leaves Pending
    leaves_pending = frappe.db.count("Leave Application", {
        "employee": employee,
        "from_date": ["<=", end_date],
        "to_date": [">=", start_date],
        "status": "Pending"
    })

    return {
        "working_days": working_days,
        "offs": offs,
        "public_holidays": public_holidays,
        "leaves_taken": leaves_taken,
        "leaves_pending": leaves_pending
    }
