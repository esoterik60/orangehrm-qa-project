package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.AdminPage;
import orangehrm.pages.PimPage;

import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertTrue;

public class AdminTests extends BaseTest {

    private static final String ADD_USER_URL = "admin/saveSystemUser";
    private static final List<String> USER_COLUMNS = List.of("Username", "User Role", "Employee Name", "Status", "Actions");

    /** First name of an employee of the demo, used as the autocomplete hint on the Add User form. */
    private String existingEmployeeHint() {
        PimPage list = pimPage().openList();
        List<List<String>> rows = list.rows();
        return rows.isEmpty() ? "Admin" : rows.get(0).get(1);
    }

    @Test(description = "TC-OHRM-024 Verify that Admin User Management loads with its tabs, table and buttons")
    public void tc024_userManagementPageLoads() {
        loginAsAdmin();
        AdminPage admin = adminPage().openUsers();
        assertEquals(admin.breadcrumb(), "Admin / User Management");
        assertTrue(admin.tabs().containsAll(List.of("User Management", "Job", "Organization", "Qualifications",
                "Nationalities", "Corporate Branding", "Configuration")), "Tabs: " + admin.tabs());
        assertTrue(admin.hasButton("Reset") && admin.hasButton("Search") && admin.hasButton("Add"),
                "Buttons: " + admin.buttonLabels());
        assertFalse(admin.rows().isEmpty(), "The user table must show records");
    }

    @Test(description = "TC-OHRM-025 Verify the columns of the system users table")
    public void tc025_userTableShowsAllColumns() {
        loginAsAdmin();
        AdminPage admin = adminPage().openUsers();
        assertEquals(admin.columns(), USER_COLUMNS);
        List<String> firstRow = admin.rows().get(0);
        assertTrue(firstRow.size() >= 4, "A row must show username, role, employee name and status: " + firstRow);
    }

    @Test(description = "TC-OHRM-026 Verify that the User Role filter returns only users with the chosen role")
    public void tc026_filterByRole() {
        loginAsAdmin();
        AdminPage admin = adminPage().openUsers().searchByRole("Admin");
        List<List<String>> rows = admin.rows();
        assertFalse(rows.isEmpty(), "The built-in Admin user must be listed");
        for (List<String> row : rows) {
            assertEquals(row.get(1), "Admin", "Every row must have the Admin role: " + row);
        }
    }

    @Test(description = "TC-OHRM-027 Verify that Reset clears the filters and restores the user list")
    public void tc027_resetClearsFilters() {
        loginAsAdmin();
        AdminPage admin = adminPage().openUsers();
        int before = admin.rows().size();
        admin.searchByRole("Admin");
        assertTrue(admin.rows().size() >= 1, "At least the Admin user must be listed");
        admin.reset();
        assertEquals(admin.selectedRole(), "-- Select --", "The role filter must be cleared");
        assertTrue(admin.rows().size() >= before, "The full user list must be restored: " + admin.rows().size()
                + " rows after Reset, " + before + " before the filter");
    }

    @Test(description = "TC-OHRM-028 Verify that the Add User form blocks an empty submit and marks required fields")
    public void tc028_addUserEmptySubmitBlocked() {
        loginAsAdmin();
        AdminPage admin = adminPage().openAddUser();
        admin.submit();
        List<String> errors = admin.fieldErrors();
        long required = errors.stream().filter("Required"::equals).count();
        assertTrue(required >= 4, "User Role, Employee Name, Status and Username must show Required: " + errors);
        assertTrue(admin.currentUrl().contains(ADD_USER_URL), "The form must stay open");
        assertFalse(admin.toasts().contains("Successfully Saved"), "Nothing may be saved");
    }

    @Test(groups = "known-defect", description = "TC-OHRM-029 Verify that Confirm Password shows Required on an "
            + "empty Add User form - open defect BUG-OHRM-003")
    public void tc029_addUserEmptyConfirmPasswordShowsRequired() {
        loginAsAdmin();
        AdminPage admin = adminPage().openAddUser();
        admin.submit();
        assertEquals(admin.confirmPasswordError(), "Required",
                "BUG-OHRM-003: with both password fields empty the Confirm Password field shows "
                        + "'Passwords do not match' instead of 'Required'");
    }

    @Test(description = "TC-OHRM-030 Verify that an existing username cannot be used for a new user")
    public void tc030_existingUsernameIsRejected() {
        loginAsAdmin();
        String hint = existingEmployeeHint();
        AdminPage admin = adminPage().openAddUser()
                .fillAddUser("ESS", "Enabled", hint, "Admin", "QaPass12345!", "QaPass12345!");
        admin.submit();
        assertEquals(admin.errorUnder("Username"), "Already exists");
        assertTrue(admin.currentUrl().contains(ADD_USER_URL), "The user must not be saved");
        assertFalse(admin.toasts().contains("Successfully Saved"), "Nothing may be saved");
    }

    @Test(description = "TC-OHRM-031 Verify that a weak password is rejected on the Add User form")
    public void tc031_weakPasswordIsRejected() {
        loginAsAdmin();
        String hint = existingEmployeeHint();
        AdminPage admin = adminPage().openAddUser()
                .fillAddUser("ESS", "Enabled", hint, "qa_weak_pwd_user", "123", "123");
        admin.submit();
        assertEquals(admin.errorUnder("Password"), "Should have at least 7 characters");
        assertTrue(admin.currentUrl().contains(ADD_USER_URL), "The user must not be saved");
    }

    @Test(description = "TC-OHRM-032 Verify that mismatched passwords are rejected on the Add User form")
    public void tc032_mismatchedPasswordsAreRejected() {
        loginAsAdmin();
        String hint = existingEmployeeHint();
        AdminPage admin = adminPage().openAddUser()
                .fillAddUser("ESS", "Enabled", hint, "qa_mismatch_user", "QaPass12345!", "QaPass12346!");
        admin.submit();
        assertEquals(admin.errorUnder("Confirm Password"), "Passwords do not match");
        assertTrue(admin.currentUrl().contains(ADD_USER_URL), "The user must not be saved");
    }

    @Test(description = "TC-OHRM-033 Verify that a username made of spaces only is rejected")
    public void tc033_usernameWithSpacesOnlyIsRejected() {
        loginAsAdmin();
        String hint = existingEmployeeHint();
        AdminPage admin = adminPage().openAddUser()
                .fillAddUser("ESS", "Enabled", hint, "   ", "QaPass12345!", "QaPass12345!");
        admin.submit();
        assertEquals(admin.errorUnder("Username"), "Required");
        assertTrue(admin.currentUrl().contains(ADD_USER_URL), "The user must not be saved");
    }

    @Test(description = "TC-OHRM-034 Verify that the existing username check ignores letter case")
    public void tc034_existingUsernameCheckIsCaseInsensitive() {
        loginAsAdmin();
        String hint = existingEmployeeHint();
        AdminPage admin = adminPage().openAddUser()
                .fillAddUser("ESS", "Enabled", hint, "admin", "QaPass12345!", "QaPass12345!");
        admin.submit();
        assertEquals(admin.errorUnder("Username"), "Already exists");
        assertTrue(admin.currentUrl().contains(ADD_USER_URL), "The user must not be saved");
    }
}
