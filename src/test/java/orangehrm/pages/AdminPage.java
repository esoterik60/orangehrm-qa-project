package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

/** Admin module: User Management (search, reset) and the Add User form. */
public class AdminPage extends BasePage {

    private static final String USERS_PATH = "/web/index.php/admin/viewSystemUsers";
    private static final String ADD_USER_PATH = "/web/index.php/admin/saveSystemUser";
    private static final String EMPLOYEE_HINT = "input[placeholder='Type for hints...']";
    private static final String FORM_INPUT = ".oxd-form input";

    public AdminPage(WebDriver driver) {
        super(driver);
    }

    public AdminPage openUsers() {
        goTo(USERS_PATH);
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

    public AdminPage searchByRole(String role) {
        selectOption(0, role);
        clickButton("Search");
        settle();
        return this;
    }

    public String selectedRole() {
        return text(SELECT);
    }

    public AdminPage reset() {
        clickButton("Reset");
        settle();
        return this;
    }

    public AdminPage openAddUser() {
        goTo(ADD_USER_PATH);
        waitForVisible(EMPLOYEE_HINT);
        waitForSpinnerGone();
        pause(600);
        return this;
    }

    /** Fills the whole Add User form. The employee is taken from the autocomplete list. */
    public AdminPage fillAddUser(String role, String status, String employeeHint, String username, String password,
                                 String confirmPassword) {
        selectOption(0, role);
        chooseFirstAutocomplete(EMPLOYEE_HINT, employeeHint);
        selectOption(1, status);
        // input order on the form: employee name, username, password, confirm password
        List<WebElement> inputs = findAll(FORM_INPUT).stream()
                .filter(field -> {
                    String type = field.getAttribute("type");
                    return !type.equals("checkbox") && !type.equals("file") && !type.equals("radio");
                })
                .collect(java.util.stream.Collectors.toList());
        setValue(inputs.get(1), username);
        setValue(inputs.get(2), password);
        setValue(inputs.get(3), confirmPassword);
        pause(300);
        return this;
    }

    public AdminPage submit() {
        clickFormSubmit();
        return this;
    }

    public String confirmPasswordError() {
        return errorUnder("Confirm Password");
    }
}
