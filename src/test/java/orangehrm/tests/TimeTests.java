package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.TimePage;

import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertTrue;

public class TimeTests extends BaseTest {

    private static final List<String> TIME_TABS = List.of("Timesheets", "Attendance", "Reports", "Project Info");
    private static final List<String> TIMESHEET_COLUMNS = List.of("Employee Name", "Timesheet Period", "Actions");

    @Test(description = "TC-OHRM-051 Verify that Time > Timesheets loads with tabs, columns and View buttons")
    public void tc051_timesheetsPageLoads() {
        loginAsAdmin();
        TimePage time = timePage().openTimesheets();
        assertEquals(time.tabs(), TIME_TABS);
        assertEquals(time.columns(), TIMESHEET_COLUMNS);
        assertTrue(time.bodyText().contains("Timesheets Pending Action"), "Pending timesheets section must be shown");
        assertTrue(time.recordsText().contains("Records Found"), "Records text: " + time.recordsText());
        assertTrue(time.buttonLabelsOnPage().contains("View"), "Every row needs a View button");
    }

    @Test(description = "TC-OHRM-052 Verify that a timesheet can be opened for an employee")
    public void tc052_timesheetOpens() {
        loginAsAdmin();
        TimePage time = timePage().openTimesheets().openFirstTimesheet();
        assertTrue(time.currentUrl().contains("time/viewTimesheet"), time.currentUrl());
        String body = time.bodyText();
        assertTrue(body.contains("Timesheet for"), "The timesheet heading must show the employee name");
        assertTrue(body.contains("Timesheet Period") && body.contains("Project Activity"),
                "The timesheet table must show the period and activity columns");
    }

    @Test(description = "TC-OHRM-053 Verify that Time > Attendance > Employee Records loads with attendance rows")
    public void tc053_attendanceRecordsLoad() {
        loginAsAdmin();
        TimePage time = timePage().openAttendance();
        String body = time.bodyText();
        assertTrue(body.contains("Employee Attendance Records"), "Attendance page heading must be shown");
        assertTrue(time.columns().contains("Total Duration (Hours)"), "Columns: " + time.columns());
        assertFalse(time.rows().isEmpty(), "Attendance records must be listed");
    }

    @Test(description = "TC-OHRM-054 Verify that the Attendance, Reports and Project Info tabs open their pages")
    public void tc054_timeTabsOpenTheirPages() {
        loginAsAdmin();
        TimePage time = timePage().openTimesheets().clickTabItem("Attendance", "My Records");
        waitUntil(() -> time.currentUrl().contains("attendance/viewMyAttendanceRecord"), time.currentUrl());
        assertTrue(time.bodyText().contains("My Attendance Records"), "My Attendance Records page must load");

        timePage().openTimesheets().clickTabItem("Reports", "Project Reports");
        waitUntil(() -> time.currentUrl().contains("displayProjectReportCriteria"), time.currentUrl());
        assertTrue(timePage().bodyText().contains("Project Report"), "Project Report criteria page must load");

        timePage().openTimesheets().clickTabItem("Project Info", "Customers");
        waitUntil(() -> timePage().currentUrl().contains("time/viewCustomers"), timePage().currentUrl());
        assertTrue(timePage().bodyText().contains("Customers"), "Customers page must load");
    }
}
