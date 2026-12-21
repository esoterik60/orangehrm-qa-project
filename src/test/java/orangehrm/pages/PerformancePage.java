package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

public class PerformancePage extends BasePage {

    private static final String PATH = "/web/index.php/performance/searchEvaluatePerformanceReview";

    public PerformancePage(WebDriver driver) {
        super(driver);
    }

    public PerformancePage openManageReviews() {
        goTo(PATH);
        waitForVisible(TOPBAR_TAB);
        waitForSpinnerGone();
        pause(800);
        return this;
    }

    public List<String> tabs() {
        return texts(TOPBAR_TAB);
    }

    public PerformancePage clickTab(String label) {
        for (WebElement tab : findAll(TOPBAR_TAB)) {
            if (tab.getText().trim().equals(label)) {
                tab.click();
                break;
            }
        }
        pause(1500);
        waitForSpinnerGone();
        return this;
    }
}
