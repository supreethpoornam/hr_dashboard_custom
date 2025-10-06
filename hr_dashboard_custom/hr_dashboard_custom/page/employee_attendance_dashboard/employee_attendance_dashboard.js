frappe.pages['employee_attendance_dashboard'].on_page_load = function (wrapper) {
    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Employee Attendance Dashboard',
        single_column: true
    });

    // Month Selector
    const currentMonth = new Date().getMonth() + 1;
    const currentYear = new Date().getFullYear();

    const monthSelect = $(`
        <div style="margin: 20px;">
            <label>Select Month: </label>
            <select id="month-select" style="margin-right: 10px;">
                ${[...Array(12).keys()].map(m =>
                    `<option value="${m + 1}" ${m + 1 === currentMonth ? "selected" : ""}>
                        ${new Date(0, m).toLocaleString('default', { month: 'long' })}
                    </option>`
                ).join('')}
            </select>
            <select id="year-select">
                ${[currentYear - 1, currentYear, currentYear + 1].map(y =>
                    `<option value="${y}" ${y === currentYear ? "selected" : ""}>${y}</option>`
                ).join('')}
            </select>
            <button class="btn btn-primary btn-sm" id="fetch-data">Fetch</button>
        </div>
    `);
    $(monthSelect).appendTo(page.body);

    // Data Container
    $(`<div id="attendance-summary" style="padding:20px;">
        <h3>Loading attendance summary...</h3>
    </div>`).appendTo(page.body);

    // Fetch & render
    const load_summary = (month, year) => {
        $("#attendance-summary").html("<h3>Loading...</h3>");
        frappe.call({
            method: "hr_dashboard_custom.hr_dashboard_custom.page.employee_attendance_dashboard.employee_attendance_dashboard.get_summary",
            args: { month, year },
            callback: function (r) {
                if (r.message) {
                    let html = `<h3>Attendance Summary for ${new Date(year, month - 1).toLocaleString('default', { month: 'long', year: 'numeric' })}</h3>`;
                    html += "<table class='table table-bordered'><tr><th>Employee</th><th>Working Days</th><th>Leaves</th><th>Holidays</th></tr>";
                    r.message.forEach(row => {
                        html += `<tr>
                            <td>${row.name}</td>
                            <td>${row.working_days}</td>
                            <td>${row.leaves}</td>
                            <td>${row.holidays}</td>
                        </tr>`;
                    });
                    html += "</table>";
                    $("#attendance-summary").html(html);
                } else {
                    $("#attendance-summary").html("<p>No data found.</p>");
                }
            }
        });
    };

    // Initial load
    load_summary(currentMonth, currentYear);

    // On button click
    $(document).on("click", "#fetch-data", function () {
        const selectedMonth = $("#month-select").val();
        const selectedYear = $("#year-select").val();
        load_summary(selectedMonth, selectedYear);
    });
};
