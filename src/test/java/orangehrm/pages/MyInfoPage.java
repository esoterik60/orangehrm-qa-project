package orangehrm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

/** My Info module: Personal Details, Contact Details and Update Password. */
public class MyInfoPage extends BasePage {

    private static final String MY_DETAILS_PATH = "/web/index.php/pim/viewMyDetails";
    private static final String PASSWORD_PATH = "/web/index.php/pim/updatePassword";
    private static final String FIRST_NAME = "input[name='firstName']";
    private static final String TAB_ITEM = ".orangehrm-tabs-item";
    private static final String WORK_EMAIL =
            "//label[normalize-space()='Work Email']/ancestor::div[contains(@class,'oxd-input-group')]//input";
    private static final String PASSWORD_FIELD = ".oxd-form input[type='password']";

    public MyInfoPage(WebDriver driver) {
        super(driver);
    }

    public MyInfoPage openPersonalDetails() {
        goTo(MY_DETAILS_PATH);
        waitForUrl("viewPersonalDetails");
        waitUntil(() -> !findAll(FIRST_NAME).isEmpty()
                && !attributeOf(FIRST_NAME, "value").isEmpty(), "personal details form with first name");
        waitForSpinnerGone();
        pause(500);
        return this;
    }

    public List<String> sectionTabs() {
        return texts(TAB_ITEM);
    }

    public String firstNameValue() {
        return attributeOf(FIRST_NAME, "value");
    }

    public MyInfoPage clearFirstNameAndSave() {
        setValue(FIRST_NAME, "");
        clickFirstSubmit();
        pause(500);
        return this;
    }

    public void reloadAndWaitForFirstName() {
        reload();
        waitUntil(() -> !findAll(FIRST_NAME).isEmpty()
                && !attributeOf(FIRST_NAME, "value").isEmpty(), "first name after reload");
        waitForSpinnerGone();
    }

    public MyInfoPage openContactDetails() {
        goTo(MY_DETAILS_PATH);
        waitForUrl("viewPersonalDetails");
        waiter().until(d -> !d.findElements(By.cssSelector(TAB_ITEM)).isEmpty());
        pause(400);
        for (WebElement tab : findAll(TAB_ITEM)) {
            if (tab.getText().trim().equals("Contact Details")) {
                tab.click();
                break;
            }
        }
        waiter().until(d -> d.findElements(By.xpath(WORK_EMAIL)).size() == 1);
        waitForSpinnerGone();
        pause(900);
        return this;
    }

    public List<String> contactFieldLabels() {
        return texts(".oxd-form .oxd-label");
    }

    public String workEmailValue() {
        return visibleX(WORK_EMAIL).getAttribute("value");
    }

    public MyInfoPage setWorkEmail(String email) {
        setValueX(WORK_EMAIL, email);
        pause(300);
        return this;
    }

    public MyInfoPage saveContactDetails() {
        clickFirstSubmit();
        pause(1000);
        return this;
    }

    public void reloadAndWaitForWorkEmail() {
        reload();
        waiter().until(d -> d.findElements(By.xpath(WORK_EMAIL)).size() == 1
                && !d.findElement(By.xpath(WORK_EMAIL)).getAttribute("value").isEmpty());
        waitForSpinnerGone();
    }

    public MyInfoPage openUpdatePassword() {
        goTo(PASSWORD_PATH);
        waiter().until(d -> d.findElements(By.cssSelector(PASSWORD_FIELD)).size() == 3);
        waitForSpinnerGone();
        pause(500);
        return this;
    }

    public List<String> passwordFieldTypes() {
        return findAll(PASSWORD_FIELD).stream()
                .map(field -> field.getAttribute("type"))
                .collect(java.util.stream.Collectors.toList());
    }

    public MyInfoPage fillPasswords(String current, String password, String confirmPassword) {
        List<WebElement> fields = findAll(PASSWORD_FIELD);
        setValue(fields.get(0), current);
        setValue(fields.get(1), password);
        setValue(fields.get(2), confirmPassword);
        pause(300);
        return this;
    }

    public String confirmPasswordError() {
        return errorUnder("Confirm Password");
    }

    public MyInfoPage submitPassword() {
        clickFirstSubmit();
        pause(500);
        return this;
    }

    private void clickFirstSubmit() {
        findAll(".oxd-form button[type='submit']").get(0).click();
    }
}
