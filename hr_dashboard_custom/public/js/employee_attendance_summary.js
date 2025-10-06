frappe.ui.form.on('Employee Attendance Summary', {
    refresh(frm) {
        if(!frm.doc.__islocal){
            frappe.call({
                method: "hr_dashboard_custom.hr_dashboard_custom.doctype.employee_attendance_summary.employee_attendance_summary.calculate_summary",
                args: {
                    employee: frm.doc.employee,
                    month: frm.doc.month
                },
                callback: function(r) {
                    if(r.message){
                        frm.set_value("working_days", r.message.working_days);
                        frm.set_value("offs", r.message.offs);
                        frm.set_value("public_holidays", r.message.public_holidays);
                        frm.set_value("leaves_taken", r.message.leaves_taken);
                        frm.set_value("leaves_pending", r.message.leaves_pending);
                    }
                }
            })
        }
    }
});
