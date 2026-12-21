package orangehrm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.Keys;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.interactions.Actions;
import orangehrm.core.BasePage;

import java.util.List;

/** Leave module: Leave List, My Leave, Apply Leave and Assign Leave. */
public class LeavePage extends BasePage {

    private static final String LIST_PATH = "/web/index.php/leave/viewLeaveList";
    private static final String MY_LEAVE_PATH = "/web/index.php/leave/viewMyLeaveList";
    private static final String APPLY_PATH = "/web/index.php/leave/applyLeave";
    private static final String ASSIGN_PATH = "/web/index.php/leave/assignLeave";
    private static final String NAME_HINT = "input[placeholder='Type for hints...']";
    private static final String DATE_INPUT = ".oxd-date-input input";

    public LeavePage(WebDriver driver) {
        super(driver);
    }

    public LeavePage openList() {
        goTo(LIST_PATH);
        waitForVisible(TABLE_HEADER);
        settle();
        pause(600);
        return this;
    }

    public List<String> tabs() {
        return texts(TOPBAR_TAB);
    }

    public List<String> columns() {
        return texts(TABLE_TH);
    }

    /** Types both dates with real key presses. The date format of the demo is yyyy-dd-mm. */
    public LeavePage setDateRange(String from, String to) {
        List<WebElement> dates = findAll(DATE_INPUT);
        replaceDate(dates.get(0), from);
        replaceDate(dates.get(1), to);
        pause(400);
        return this;
    }

    private void replaceDate(WebElement input, String value) {
        input.click();
        new Actions(driver())
                .keyDown(Keys.CONTROL).sendKeys("a").keyUp(Keys.CONTROL)
                .sendKeys(Keys.DELETE)
                .perform();
        input.sendKeys(value);
    }

    public LeavePage search() {
        clickButton("Search");
        pause(1800);
        return this;
    }

    public LeavePage openApplyLeave() {
        goTo(APPLY_PATH);
        waitUntil(() -> bodyText().contains("No Leave Types with Leave Balance")
                || !findAll(SELECT).isEmpty(), "apply leave page content");
        waitForSpinnerGone();
        return this;
    }

    public boolean noLeaveTypesMessage() {
        return bodyText().contains("No Leave Types with Leave Balance");
    }

    public LeavePage openAssignLeave() {
        goTo(ASSIGN_PATH);
        waitForVisible(NAME_HINT);
        waitForSpinnerGone();
        pause(800);
        return this;
    }

    public LeavePage chooseEmployee(String hint) {
        chooseFirstAutocomplete(NAME_HINT, hint);
        return this;
    }

    public String formText() {
        return text(".oxd-form").replaceAll("\\s+", " ");
    }

    public List<String> leaveTypeOptions() {
        return dropdownOptions(0);
    }

    public LeavePage selectLeaveType(String leaveType) {
        selectOption(0, leaveType);
        return this;
    }

    public String selectedLeaveType() {
        return text(SELECT);
    }

    public LeavePage submitAssign() {
        clickButton("Assign");
        pause(1500);
        return this;
    }

    public LeavePage openMyLeave() {
        goTo(MY_LEAVE_PATH);
        waitForVisible(TABLE_HEADER);
        waitForSpinnerGone();
        pause(800);
        return this;
    }
}
