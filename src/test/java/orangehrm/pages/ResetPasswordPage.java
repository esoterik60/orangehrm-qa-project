package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import orangehrm.core.BasePage;

public class ResetPasswordPage extends BasePage {

    private static final String USERNAME = "input[name='username']";

    public ResetPasswordPage(WebDriver driver) {
        super(driver);
    }

    public boolean isLoaded() {
        waitForVisible(USERNAME);
        return currentUrl().contains("requestPasswordResetCode");
    }

    public ResetPasswordPage submitUsername(String username) {
        setValue(USERNAME, username);
        clickFormSubmit();
        waitForUrl("auth/sendPasswordReset");
        return this;
    }

    public String resultMessage() {
        waitForBodyText("Reset password link");
        return bodyText();
    }
}
