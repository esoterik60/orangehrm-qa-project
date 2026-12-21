package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import orangehrm.core.BasePage;

public class MaintenancePage extends BasePage {

    private static final String PATH = "/web/index.php/maintenance/viewMaintenanceModule";
    private static final String CANCEL = "//button[normalize-space()='Cancel']";

    public MaintenancePage(WebDriver driver) {
        super(driver);
    }

    public MaintenancePage open() {
        goTo(PATH);
        visibleX(CANCEL);
        pause(600);
        return this;
    }

    public boolean hasConfirmDialog() {
        return hasButton("Cancel") && hasButton("Confirm");
    }

    public DashboardPage cancel() {
        clickButton("Cancel");
        waitForUrl("dashboard/index");
        return new DashboardPage(driver()).waitForLoad();
    }
}
