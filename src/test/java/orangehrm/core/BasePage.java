package orangehrm.core;

import org.openqa.selenium.By;
import org.openqa.selenium.Keys;
import org.openqa.selenium.NoSuchElementException;
import org.openqa.selenium.TimeoutException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.interactions.Actions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.function.BooleanSupplier;
import java.util.stream.Collectors;

/**
 * Parent of every page object. The driver and the wait are private here: a page class keeps its
 * own private selector strings and turns them into By objects, so no test ever sees a locator.
 */
public abstract class BasePage {

    protected static final String TABLE_HEADER = ".oxd-table-header";
    protected static final String TABLE_TH = ".oxd-table-header .oxd-table-th";
    protected static final String TABLE_ROW = ".oxd-table-card";
    protected static final String TABLE_CELL = ".oxd-table-cell";
    protected static final String FIELD_ERROR = ".oxd-input-field-error-message";
    protected static final String TOAST = ".oxd-toast-content-text";
    protected static final String SELECT = ".oxd-select-text";
    protected static final String TOPBAR_TAB = ".oxd-topbar-body-nav-tab";
    protected static final String DROPDOWN_OPTION = ".oxd-select-dropdown .oxd-select-option";
    protected static final String AUTOCOMPLETE_OPTION = ".oxd-autocomplete-option";
    protected static final String SPINNER = ".oxd-loading-spinner";

    private final WebDriver driver;
    private final WebDriverWait wait;

    protected BasePage(WebDriver driver) {
        this.driver = driver;
        this.wait = new WebDriverWait(driver, Duration.ofSeconds(Config.TIMEOUT_SECONDS));
    }

    /** Only the page objects use the browser, and only through these helpers. */
    protected WebDriver driver() {
        return driver;
    }

    protected WebDriverWait waiter() {
        return wait;
    }

    private static By css(String selector) {
        return By.cssSelector(selector);
    }

    private static By xpath(String expression) {
        return By.xpath(expression);
    }

    protected void goTo(String path) {
        driver.get(Config.BASE_URL + path);
    }

    protected WebElement visible(String selector) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(css(selector)));
    }

    protected WebElement visibleX(String expression) {
        return wait.until(ExpectedConditions.visibilityOfElementLocated(xpath(expression)));
    }

    protected List<WebElement> present(String selector) {
        return wait.until(ExpectedConditions.presenceOfAllElementsLocatedBy(css(selector)));
    }

    protected List<WebElement> findAll(String selector) {
        return driver.findElements(css(selector));
    }

    protected void click(String selector) {
        wait.until(ExpectedConditions.elementToBeClickable(css(selector))).click();
    }

    protected void clickX(String expression) {
        wait.until(ExpectedConditions.elementToBeClickable(xpath(expression))).click();
    }

    protected void clickButton(String label) {
        clickX("//button[normalize-space()='" + label + "']");
    }

    public boolean hasButton(String label) {
        return !driver.findElements(xpath("//button[normalize-space()='" + label + "']")).isEmpty();
    }

    protected void clickFormSubmit() {
        click("button[type='submit']");
    }

    /** Replaces the content of an input with real key presses. Use it for masked and date inputs. */
    protected void type(String selector, String text) {
        WebElement element = visible(selector);
        element.click();
        new Actions(driver)
                .keyDown(Keys.CONTROL).sendKeys("a").keyUp(Keys.CONTROL)
                .sendKeys(Keys.DELETE)
                .perform();
        if (text != null && !text.isEmpty()) {
            element.sendKeys(text);
        }
    }

    /**
     * Sets a value the way a user paste would: through the native value setter and an input event.
     * Vue forms ignore WebElement.clear() on some fields, this always updates the model.
     */
    protected void setValue(WebElement element, String value) {
        ((org.openqa.selenium.JavascriptExecutor) driver).executeScript(
                "const el = arguments[0]; const value = arguments[1];"
                        + "const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;"
                        + "setter.call(el, value);"
                        + "el.dispatchEvent(new Event('input', {bubbles: true}));"
                        + "el.dispatchEvent(new Event('change', {bubbles: true}));",
                element, value);
    }

    protected void setValue(String selector, String value) {
        setValue(visible(selector), value);
    }

    protected void setValueX(String expression, String value) {
        setValue(visibleX(expression), value);
    }

    protected String text(String selector) {
        return visible(selector).getText().trim();
    }

    public String bodyText() {
        return driver.findElement(By.tagName("body")).getText();
    }

    protected String attributeOf(String selector, String attribute) {
        return driver.findElement(css(selector)).getAttribute(attribute);
    }

    public boolean isVisible(String selector) {
        try {
            return driver.findElement(css(selector)).isDisplayed();
        } catch (NoSuchElementException e) {
            return false;
        }
    }

    protected boolean isAbsent(String selector) {
        return driver.findElements(css(selector)).isEmpty();
    }

    protected List<String> texts(String selector) {
        return driver.findElements(css(selector)).stream()
                .map(element -> element.getText().replaceAll("\\s+", " ").trim())
                .filter(value -> !value.isEmpty())
                .collect(Collectors.toList());
    }

    public List<String> buttonLabels() {
        return driver.findElements(By.tagName("button")).stream()
                .map(element -> element.getText().replaceAll("\\s+", " ").trim())
                .filter(value -> !value.isEmpty())
                .collect(Collectors.toList());
    }

    /** Rows of the visible oxd table, each row is the list of non-empty cell texts. */
    public List<List<String>> rows() {
        List<List<String>> result = new ArrayList<>();
        for (WebElement row : findAll(TABLE_ROW)) {
            List<String> cells = new ArrayList<>();
            for (WebElement cell : row.findElements(css(TABLE_CELL))) {
                String value = cell.getText().replaceAll("\\s+", " ").trim();
                if (!value.isEmpty()) {
                    cells.add(value);
                }
            }
            result.add(cells);
        }
        return result;
    }

    public String recordsText() {
        for (WebElement element : findAll(".oxd-text--span, .oxd-text")) {
            String value = element.getText().trim();
            if (value.contains("Records Found") || value.contains("Record Found")) {
                return value;
            }
        }
        return "";
    }

    /** Selects an option in the dropdown with the given index, e.g. 0 for the first oxd-select. */
    protected void selectOption(int index, String option) {
        findAll(SELECT).get(index).click();
        wait.until(ExpectedConditions.presenceOfAllElementsLocatedBy(css(DROPDOWN_OPTION)));
        for (WebElement candidate : findAll(DROPDOWN_OPTION)) {
            if (candidate.getText().trim().equals(option)) {
                candidate.click();
                pause(300);
                return;
            }
        }
        throw new AssertionError("Dropdown option not found: " + option);
    }

    /** Reads all options of the dropdown with the given index and closes it again. */
    protected List<String> dropdownOptions(int index) {
        findAll(SELECT).get(index).click();
        wait.until(ExpectedConditions.presenceOfAllElementsLocatedBy(css(DROPDOWN_OPTION)));
        List<String> options = texts(DROPDOWN_OPTION);
        findAll(SELECT).get(index).click();
        pause(300);
        return options;
    }

    protected void chooseFirstAutocomplete(String inputSelector, String hint) {
        WebElement input = visible(inputSelector);
        input.click();
        input.sendKeys(hint);
        wait.until(ExpectedConditions.presenceOfAllElementsLocatedBy(css(AUTOCOMPLETE_OPTION)));
        findAll(AUTOCOMPLETE_OPTION).get(0).click();
        pause(400);
    }

    /** The validation message shown below the field with the given label. */
    public String errorUnder(String label) {
        By locator = xpath("//label[normalize-space()='" + label + "']/ancestor::div[contains(@class,'oxd-input-group')]"
                + "//span[contains(@class,'oxd-input-field-error-message')]");
        wait.until(ExpectedConditions.visibilityOfElementLocated(locator));
        return driver.findElement(locator).getText().trim();
    }

    public List<String> fieldErrors() {
        wait.until(ExpectedConditions.visibilityOfElementLocated(css(FIELD_ERROR)));
        return texts(FIELD_ERROR);
    }

    public List<String> toasts() {
        return texts(TOAST);
    }

    protected void waitForToast(String fragment) {
        wait.until(d -> d.findElements(css(TOAST)).stream()
                .anyMatch(element -> element.getText().contains(fragment)));
    }

    protected void waitForUrl(String fragment) {
        wait.until(ExpectedConditions.urlContains(fragment));
    }

    protected void waitForVisible(String selector) {
        wait.until(ExpectedConditions.visibilityOfElementLocated(css(selector)));
    }

    protected void waitForInvisible(String selector) {
        wait.until(ExpectedConditions.invisibilityOfElementLocated(css(selector)));
    }

    protected void waitForBodyText(String fragment) {
        wait.until(d -> d.findElement(By.tagName("body")).getText().contains(fragment));
    }

    protected void waitForSpinnerGone() {
        try {
            wait.until(d -> d.findElements(css(SPINNER)).isEmpty());
        } catch (TimeoutException ignored) {
            // a spinner that never goes away is reported by the assertion that follows
        }
    }

    /** Waits a moment for the table spinner to appear and to disappear again. */
    protected void settle() {
        pause(900);
        waitForSpinnerGone();
        pause(300);
    }

    protected void waitUntil(BooleanSupplier condition, String description) {
        try {
            wait.until(d -> condition.getAsBoolean());
        } catch (TimeoutException e) {
            throw new AssertionError("Timed out waiting for: " + description);
        }
    }

    protected void pause(long millis) {
        try {
            Thread.sleep(millis);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new AssertionError("Test interrupted", e);
        }
    }

    public String breadcrumb() {
        return String.join(" / ", texts(".oxd-topbar-header-breadcrumb h6"));
    }

    public String currentUrl() {
        return driver.getCurrentUrl();
    }

    public String browserTitle() {
        return driver.getTitle();
    }

    public void reload() {
        driver.navigate().refresh();
    }

    public void back() {
        driver.navigate().back();
    }
}
