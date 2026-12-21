package orangehrm.pages;

import org.openqa.selenium.Keys;
import org.openqa.selenium.WebDriver;
import orangehrm.core.BasePage;

import java.util.List;

public class LoginPage extends BasePage {

    private static final String LOGIN_PATH = "/web/index.php/auth/login";
    private static final String USERNAME = "input[name='username']";
    private static final String PASSWORD = "input[name='password']";
    private static final String LOGIN_BUTTON = "button[type='submit']";
    private static final String ERROR_ALERT = ".oxd-alert-content-text";
    private static final String FORGOT_LINK = ".orangehrm-login-forgot-header";
    private static final String LOGIN_FOOTER = ".orangehrm-copyright-wrapper";

    public LoginPage(WebDriver driver) {
        super(driver);
    }

    public LoginPage open() {
        goTo(LOGIN_PATH);
        waitForVisible(USERNAME);
        return this;
    }

    /** Opens any address of the application without a session, e.g. a protected module URL. */
    public LoginPage openPath(String path) {
        goTo(path);
        return this;
    }

    public LoginPage enterUsername(String username) {
        setValue(USERNAME, username);
        return this;
    }

    public LoginPage enterPassword(String password) {
        setValue(PASSWORD, password);
        return this;
    }

    public LoginPage submit(String username, String password) {
        enterUsername(username);
        enterPassword(password);
        click(LOGIN_BUTTON);
        return this;
    }

    public DashboardPage loginAs(String username, String password) {
        submit(username, password);
        waitForUrl("dashboard/index");
        return new DashboardPage(driver()).waitForLoad();
    }

    public LoginPage submitWithEnter(String username, String password) {
        enterUsername(username);
        enterPassword(password);
        visible(PASSWORD).sendKeys(Keys.ENTER);
        return this;
    }

    public String errorAlert() {
        return text(ERROR_ALERT);
    }

    public boolean hasErrorAlert() {
        return isVisible(ERROR_ALERT);
    }

    @Override
    public List<String> fieldErrors() {
        waitForVisible(FIELD_ERROR);
        return texts(FIELD_ERROR);
    }

    public boolean isForgotLinkVisible() {
        return isVisible(FORGOT_LINK);
    }

    public String passwordFieldType() {
        return attributeOf(PASSWORD, "type");
    }

    public boolean hasCredentialsHint() {
        String body = bodyText();
        return body.contains("Username : Admin") && body.contains("Password : admin123");
    }

    public String footerText() {
        return text(LOGIN_FOOTER);
    }

    public ResetPasswordPage openForgotPassword() {
        click(FORGOT_LINK);
        waitForUrl("requestPasswordResetCode");
        return new ResetPasswordPage(driver());
    }

    public boolean isLoginFormVisible() {
        return isVisible(USERNAME) && isVisible(PASSWORD);
    }
}
