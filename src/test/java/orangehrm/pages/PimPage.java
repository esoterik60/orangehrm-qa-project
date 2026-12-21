package orangehrm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

/** PIM module: Employee List (search, sort, paging, delete) and the Add Employee form. */
public class PimPage extends BasePage {

    private static final String LIST_PATH = "/web/index.php/pim/viewEmployeeList";
    private static final String ADD_PATH = "/web/index.php/pim/addEmployee";
    private static final String NAME_HINT = "input[placeholder='Type for hints...']";
    private static final String FIRST_NAME = "input[name='firstName']";
    private static final String LAST_NAME = "input[name='lastName']";

    public PimPage(WebDriver driver) {
        super(driver);
    }

    public PimPage openList() {
        goTo(LIST_PATH);
        waitForVisible(TABLE_HEADER);
        settle();
        waitForVisible(TABLE_ROW);
        return this;
    }

    public List<String> columns() {
        return texts(TABLE_TH);
    }

    public PimPage searchByName(String name) {
        type(NAME_HINT, name);
        pause(1300);
        clickButton("Search");
        settle();
        return this;
    }

    public PimPage searchById(String employeeId) {
        By locator = By.xpath("//label[normalize-space()='Employee Id']/ancestor::div[contains(@class,'oxd-input-group')]//input");
        WebElement field = waiter().until(d -> d.findElement(locator));
        setValue(field, employeeId);
        clickButton("Search");
        settle();
        return this;
    }

    public PimPage reset() {
        clickButton("Reset");
        settle();
        waitUntil(() -> attributeOf(NAME_HINT, "value").isEmpty(), "employee name search field to clear");
        return this;
    }

    public PimPage sortByFirstName() {
        for (WebElement header : findAll(TABLE_TH)) {
            if (header.getText().contains("First")) {
                header.click();
                break;
            }
        }
        settle();
        return this;
    }

    public PimPage openPage(String pageNumber) {
        clickButton(pageNumber);
        settle();
        return this;
    }

    public boolean noRecordsShown() {
        return bodyText().contains("No Records Found");
    }

    public String searchNameValue() {
        return attributeOf(NAME_HINT, "value");
    }

    /** First-name cell text exactly as shown (whitespace kept), needed for the sort check. */
    public List<String> firstNames(int limit) {
        List<String> result = new java.util.ArrayList<>();
        for (WebElement row : findAll(TABLE_ROW)) {
            if (result.size() >= limit) {
                break;
            }
            List<WebElement> cells = row.findElements(By.cssSelector(TABLE_CELL));
            if (cells.size() > 2) {
                result.add(cells.get(2).getText().trim());
            }
        }
        return result;
    }

    public PimPage openAddEmployee() {
        goTo(ADD_PATH);
        waitForVisible(FIRST_NAME);
        waitForSpinnerGone();
        pause(700);
        return this;
    }

    private WebElement employeeIdField() {
        return findAll(".oxd-form .oxd-input").get(3);
    }

    public String employeeIdValue() {
        return employeeIdField().getAttribute("value");
    }

    /** Fills the employee number explicitly. The field is pre-filled, so the value is set directly. */
    public PimPage setEmployeeId(String employeeId) {
        setValue(employeeIdField(), employeeId);
        pause(300);
        return this;
    }

    public PimPage fillNames(String firstName, String lastName) {
        setValue(FIRST_NAME, firstName);
        setValue(LAST_NAME, lastName);
        return this;
    }

    public PimPage submitEmployee() {
        clickFormSubmit();
        return this;
    }

    /** Saves an employee and waits for the personal details page of the new record. */
    public PimPage addEmployee(String firstName, String lastName) {
        openAddEmployee();
        fillNames(firstName, lastName);
        submitEmployee();
        waitForUrl("viewPersonalDetails");
        waitForSpinnerGone();
        // The profile data loads after the URL changes, so wait for the name and the section title.
        waitUntil(() -> bodyText().contains(firstName) && bodyText().contains(lastName),
                "the new employee name on the profile page");
        waitForBodyText("Personal Details");
        pause(300);
        return this;
    }

    /** Deletes every employee whose row contains the given first and last name. */
    public PimPage deleteEmployee(String firstName, String lastName) {
        openList();
        searchByName(firstName + " " + lastName);
        for (WebElement card : findAll(TABLE_ROW)) {
            String rowText = card.getText();
            if (rowText.contains(firstName) && rowText.contains(lastName)) {
                List<WebElement> buttons = card.findElements(By.tagName("button"));
                buttons.get(buttons.size() - 1).click();
                clickButton("Yes, Delete");
                waitForToast("Successfully Deleted");
                settle();
                return this;
            }
        }
        throw new AssertionError("Employee not found for delete: " + firstName + " " + lastName);
    }
}
