package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.data.Users;
import orangehrm.pages.DashboardPage;
import orangehrm.pages.ResetPasswordPage;

import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertTrue;

public class LoginTests extends BaseTest {

    private static final String INVALID_CREDENTIALS = "Invalid credentials";

    @Test(description = "TC-OHRM-001 Verify that the OrangeHRM login page loads and shows all required elements")
    public void tc001_loginPageShowsAllRequiredElements() {
        assertEquals(loginPage().browserTitle(), "OrangeHRM");
        assertTrue(loginPage().isLoginFormVisible(), "Username and password fields must be visible");
        assertTrue(loginPage().isForgotLinkVisible(), "The Forgot your password? link must be visible");
        assertTrue(loginPage().hasCredentialsHint(), "The demo must publish its login hint on the page");
        assertTrue(loginPage().footerText().contains("OrangeHRM OS"),
                "The footer must show the product version: " + loginPage().footerText());
    }

    @Test(description = "TC-OHRM-002 Verify that a user can log in with valid credentials")
    public void tc002_loginWithValidCredentials() {
        DashboardPage dashboard = loginAsAdmin();
        assertTrue(dashboard.currentUrl().endsWith("/dashboard/index"), dashboard.currentUrl());
        assertEquals(dashboard.breadcrumb(), "Dashboard");
    }

    @Test(description = "TC-OHRM-003 Verify that the Enter key submits the login form")
    public void tc003_enterKeySubmitsLoginForm() {
        loginPage().submitWithEnter(Users.ADMIN_USERNAME, Users.ADMIN_PASSWORD);
        waitUntil(() -> loginPage().currentUrl().contains("dashboard/index"), "dashboard after pressing Enter");
        assertTrue(loginPage().currentUrl().endsWith("/dashboard/index"), loginPage().currentUrl());
    }

    @Test(description = "TC-OHRM-004 Verify the error message for a wrong password")
    public void tc004_wrongPasswordShowsError() {
        loginPage().submit(Users.ADMIN_USERNAME, "wrong_password");
        assertEquals(loginPage().errorAlert(), INVALID_CREDENTIALS);
        assertTrue(loginPage().currentUrl().contains("auth/login"), "User must stay on the login page");
    }

    @Test(description = "TC-OHRM-005 Verify the error message for an unknown username")
    public void tc005_unknownUsernameShowsError() {
        loginPage().submit("no_such_user_qa", Users.ADMIN_PASSWORD);
        assertEquals(loginPage().errorAlert(), INVALID_CREDENTIALS);
        assertTrue(loginPage().currentUrl().contains("auth/login"), "User must stay on the login page");
    }

    @Test(description = "TC-OHRM-006 Verify validation when the username field is empty")
    public void tc006_emptyUsernameShowsRequired() {
        loginPage().submit("", Users.ADMIN_PASSWORD);
        assertEquals(loginPage().fieldErrors(), List.of("Required"));
        assertTrue(loginPage().currentUrl().contains("auth/login"), "No session may be created");
    }

    @Test(description = "TC-OHRM-007 Verify validation when the password field is empty")
    public void tc007_emptyPasswordShowsRequired() {
        loginPage().submit(Users.ADMIN_USERNAME, "");
        assertEquals(loginPage().fieldErrors(), List.of("Required"));
        assertTrue(loginPage().currentUrl().contains("auth/login"), "No session may be created");
    }

    @Test(description = "TC-OHRM-008 Verify validation when both login fields are empty")
    public void tc008_bothFieldsEmptyBlockLogin() {
        loginPage().submit("", "");
        assertEquals(loginPage().fieldErrors(), List.of("Required", "Required"));
        assertFalse(loginPage().hasErrorAlert(), "No invalid credentials alert is expected before a real attempt");
        assertTrue(loginPage().currentUrl().contains("auth/login"), "No session may be created");
    }

    @Test(description = "TC-OHRM-009 Verify that a username with leading and trailing spaces is rejected")
    public void tc009_usernameWithSpacesIsRejected() {
        loginPage().submit(" Admin ", Users.ADMIN_PASSWORD);
        assertEquals(loginPage().errorAlert(), INVALID_CREDENTIALS);
        assertTrue(loginPage().currentUrl().contains("auth/login"), "User must stay on the login page");
    }

    @Test(description = "TC-OHRM-010 Verify that the password input is masked")
    public void tc010_passwordFieldMasksInput() {
        loginPage().enterPassword(Users.ADMIN_PASSWORD);
        assertEquals(loginPage().passwordFieldType(), "password", "Input type must hide the characters");
    }

    @Test(description = "TC-OHRM-011 Verify that the Forgot your password? link opens the reset form")
    public void tc011_forgotPasswordOpensResetForm() {
        ResetPasswordPage resetPage = loginPage().openForgotPassword();
        assertTrue(resetPage.isLoaded(), "Reset password form must open: " + resetPage.currentUrl());
        resetPage.submitUsername(Users.ADMIN_USERNAME);
        assertTrue(resetPage.currentUrl().contains("auth/sendPasswordReset"), resetPage.currentUrl());
        assertTrue(resetPage.resultMessage().contains("Reset password"),
                "A result message must be displayed: " + resetPage.resultMessage());
    }
}
