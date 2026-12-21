package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import orangehrm.core.BasePage;

import java.util.List;

public class DashboardPage extends BasePage {

    private static final String BREADCRUMB = ".oxd-topbar-header-breadcrumb";
    private static final String WIDGET_TITLE = ".orangehrm-dashboard-widget-header .oxd-text";

    public DashboardPage(WebDriver driver) {
        super(driver);
    }

    public DashboardPage waitForLoad() {
        waitForUrl("dashboard/index");
        waitForVisible(WIDGET_TITLE);
        waitForSpinnerGone();
        return this;
    }

    public String breadcrumb() {
        return text(BREADCRUMB).replaceAll("\\s+", " ");
    }

    public List<String> widgetTitles() {
        return texts(WIDGET_TITLE);
    }

    public SideMenu sideMenu() {
        return new SideMenu(driver());
    }

    public HeaderComponent header() {
        return new HeaderComponent(driver());
    }
}
