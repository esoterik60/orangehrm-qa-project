package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.LeavePage;

import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertTrue;

public class LeaveTests extends BaseTest {

    private static final List<String> LEAVE_TABS = List.of("Apply", "My Leave", "Entitlements", "Reports",
            "Configure", "Leave List", "Assign Leave");
    private static final List<String> LEAVE_COLUMNS = List.of("Date", "Employee Name", "Leave Type",
            "Leave Balance (Days)", "Number of Days", "Status", "Comments", "Actions");

    @Test(description = "TC-OHRM-045 Verify that the Leave module shows its tabs, the Leave List table and My Leave")
    public void tc045_leaveModuleLoads() {
        loginAsAdmin();
        LeavePage leave = leavePage().openList();
        assertEquals(leave.tabs(), LEAVE_TABS);
        assertEquals(leave.columns(), LEAVE_COLUMNS);
        leave.openMyLeave();
        assertTrue(leave.bodyText().contains("My Leave List"), "The My Leave page must load");
    }

    @Test(description = "TC-OHRM-046 Verify that Leave List rejects a To date that is before the From date")
    public void tc046_toDateBeforeFromDateIsRejected() {
        loginAsAdmin();
        LeavePage leave = leavePage().openList().setDateRange("2027-20-12", "2027-10-12");
        leave.search();
        List<String> errors = leave.fieldErrors();
        assertTrue(errors.contains("To date should be after from date"), "Errors: " + errors);
    }

    @Test(description = "TC-OHRM-047 Verify that Leave List rejects an invalid date format")
    public void tc047_invalidDateFormatIsRejected() {
        loginAsAdmin();
        LeavePage leave = leavePage().openList().setDateRange("2027-20-122027-10-12", "2027-10-12");
        leave.search();
        List<String> errors = leave.fieldErrors();
        assertTrue(errors.contains("Should be a valid date in yyyy-dd-mm format"), "Errors: " + errors);
    }

    @Test(description = "TC-OHRM-048 Verify the Apply Leave message when the user has no leave balance")
    public void tc048_applyLeaveWithoutBalanceShowsMessage() {
        loginAsAdmin();
        LeavePage leave = leavePage().openApplyLeave();
        assertTrue(leave.noLeaveTypesMessage(),
                "The demo Admin has no leave entitlement, so the empty state message must be shown");
    }

    @Test(description = "TC-OHRM-049 Verify that Assign Leave blocks an empty submit with Required errors")
    public void tc049_assignLeaveEmptySubmitBlocked() {
        loginAsAdmin();
        LeavePage leave = leavePage().openAssignLeave().submitAssign();
        assertEquals(leave.fieldErrors(), List.of("Required", "Required", "Required", "Required"));
        assertTrue(leave.currentUrl().contains("leave/assignLeave"), "The form must stay open");
    }

    @Test(description = "TC-OHRM-050 Verify that Assign Leave loads the leave types and balance for an employee")
    public void tc050_assignLeaveShowsLeaveTypesAndBalance() {
        loginAsAdmin();
        String hint = pimPage().openList().rows().get(0).get(1);
        LeavePage leave = leavePage().openAssignLeave().chooseEmployee(hint);
        waitUntil(() -> leave.formText().contains("Day(s)"), "leave balance to load: " + leave.formText());
        List<String> options = leave.leaveTypeOptions();
        assertTrue(options.size() >= 10, "The demo must offer leave types: " + options);
        assertTrue(options.contains("CAN - Vacation"), "Options: " + options);
        leave.selectLeaveType("CAN - Vacation");
        assertEquals(leave.selectedLeaveType(), "CAN - Vacation");
    }
}
