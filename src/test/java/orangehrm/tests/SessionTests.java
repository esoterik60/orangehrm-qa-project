package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.LoginPage;
import orangehrm.pages.SideMenu;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertTrue;

public class SessionTests extends BaseTest {

    @Test(description = "TC-OHRM-012 Verify that a protected page cannot be opened without a session")
    public void tc012_protectedPageRequiresLogin() {
        LoginPage page = loginPage().openPath("/web/index.php/pim/viewEmployeeList");
        waitUntil(() -> page.currentUrl().contains("auth/login"), "redirect to the login page");
        waitUntil(page::isLoginFormVisible, "login form after the redirect");
        assertTrue(page.isLoginFormVisible(), "The login form must be shown for a direct module request");
        assertFalse(page.bodyText().contains("Employee Information"), "No module content may be shown");
    }

    @Test(description = "TC-OHRM-013 Verify that Logout ends the session and protected URLs require a new login")
    public void tc013_logoutEndsSession() {
        LoginPage afterLogout = loginAsAdmin().header().logout();
        assertTrue(afterLogout.currentUrl().contains("auth/login"), afterLogout.currentUrl());
        assertTrue(afterLogout.isLoginFormVisible(), "The login form must be shown after logout");
        LoginPage direct = afterLogout.openPath("/web/index.php/dashboard/index");
        waitUntil(() -> direct.currentUrl().contains("auth/login"), "login redirect after a direct dashboard request");
        waitUntil(direct::isLoginFormVisible, "login form after a direct dashboard request");
        assertTrue(direct.isLoginFormVisible(), "The dashboard must not be reachable after logout");
    }

    @Test(groups = "known-defect", description = "TC-OHRM-014 Verify that the browser Back button does not show "
            + "protected data after logout - open defect BUG-OHRM-001")
    public void tc014_backAfterLogoutDoesNotShowProtectedPage() {
        loginAsAdmin();
        SideMenu menu = sideMenu().openModule("PIM");
        waitUntil(menu::isShowingTable, "PIM employee table before logout");
        int rowsBeforeLogout = menu.rowCount();
        assertTrue(rowsBeforeLogout > 0, "The employee list must show records before logout");

        LoginPage afterLogout = menu.header().logout();
        assertTrue(afterLogout.isLoginFormVisible(), "The login form must be shown after logout");
        afterLogout.back();
        pause(2000);

        boolean loginFormVisible = afterLogout.isLoginFormVisible();
        boolean employeeTableVisible = afterLogout.isVisible(".oxd-table-card");
        assertTrue(loginFormVisible && !employeeTableVisible,
                "BUG-OHRM-001: after logout the browser Back button restores " + afterLogout.currentUrl()
                        + " and shows " + rowsBeforeLogout + " employee records without a new login");
        assertEquals(afterLogout.currentUrl().contains("auth/login"), true,
                "The user must land on the login page after Back: " + afterLogout.currentUrl());
    }
}
