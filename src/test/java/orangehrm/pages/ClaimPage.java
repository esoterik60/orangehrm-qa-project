package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

public class ClaimPage extends BasePage {

    private static final String EMPLOYEE_CLAIMS_PATH = "/web/index.php/claim/viewAssignClaim";
    private static final String SUBMIT_CLAIM_PATH = "/web/index.php/claim/submitClaim";

    public ClaimPage(WebDriver driver) {
        super(driver);
    }

    public ClaimPage openEmployeeClaims() {
        goTo(EMPLOYEE_CLAIMS_PATH);
        waitForVisible(TABLE_HEADER);
        waitForSpinnerGone();
        pause(800);
        return this;
    }

    public ClaimPage openSubmitClaim() {
        goTo(SUBMIT_CLAIM_PATH);
        waitForVisible(".oxd-form");
        waitForSpinnerGone();
        pause(800);
        return this;
    }

    public List<String> tabs() {
        return texts(TOPBAR_TAB);
    }

    public ClaimPage clickTab(String label) {
        for (WebElement tab : findAll(TOPBAR_TAB)) {
            if (tab.getText().trim().equals(label)) {
                tab.click();
                break;
            }
        }
        pause(1800);
        waitForSpinnerGone();
        return this;
    }
}
