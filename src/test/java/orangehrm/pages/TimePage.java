package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

/** Time module: Timesheets and Attendance (Employee Records), plus the tab submenus. */
public class TimePage extends BasePage {

    private static final String TIMESHEETS_PATH = "/web/index.php/time/viewEmployeeTimesheet";
    private static final String ATTENDANCE_PATH = "/web/index.php/attendance/viewAttendanceRecord";
    private static final String SUBMENU_ITEM = ".oxd-dropdown-menu li a";

    public TimePage(WebDriver driver) {
        super(driver);
    }

    public TimePage openTimesheets() {
        goTo(TIMESHEETS_PATH);
        waitForVisible(TABLE_HEADER);
        settle();
        waitForVisible(TABLE_ROW);
        return this;
    }

    public List<String> tabs() {
        return texts(TOPBAR_TAB);
    }

    public List<String> columns() {
        return texts(TABLE_TH);
    }

    public List<String> buttonLabelsOnPage() {
        return buttonLabels();
    }

    public TimePage openFirstTimesheet() {
        WebElement firstRow = visible(TABLE_ROW);
        for (WebElement button : firstRow.findElements(org.openqa.selenium.By.tagName("button"))) {
            if (button.getText().trim().equals("View")) {
                button.click();
                break;
            }
        }
        waitForUrl("viewTimesheet");
        waitForSpinnerGone();
        // The timesheet report loads after the URL changes, so wait for its heading.
        waitForBodyText("Timesheet for");
        waitForSpinnerGone();
        pause(500);
        return this;
    }

    public TimePage openAttendance() {
        goTo(ATTENDANCE_PATH);
        waitForVisible(TABLE_HEADER);
        settle();
        waitForVisible(TABLE_ROW);
        return this;
    }

    /** Opens a top tab and one entry of its dropdown, e.g. Attendance -> My Records. */
    public TimePage clickTabItem(String tabLabel, String itemLabel) {
        for (WebElement tab : findAll(TOPBAR_TAB)) {
            if (tab.getText().trim().equals(tabLabel)) {
                tab.click();
                break;
            }
        }
        pause(500);
        for (WebElement item : findAll(SUBMENU_ITEM)) {
            if (item.getText().trim().equals(itemLabel)) {
                item.click();
                break;
            }
        }
        pause(1500);
        waitForSpinnerGone();
        return this;
    }
}
