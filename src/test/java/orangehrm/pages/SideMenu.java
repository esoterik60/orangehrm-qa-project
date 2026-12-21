package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

/** Left navigation drawer with the twelve modules of the application. */
public class SideMenu extends BasePage {

    private static final String ITEM = ".oxd-main-menu-item";
    private static final String ITEM_LABEL = ".oxd-main-menu-item span";
    private static final String ACTIVE_ITEM = ".oxd-main-menu-item.active";
    private static final String TOGGLE = ".oxd-main-menu-button";
    private static final String MENU = ".oxd-main-menu";

    public SideMenu(WebDriver driver) {
        super(driver);
    }

    public List<String> items() {
        return texts(ITEM_LABEL);
    }

    public SideMenu openModule(String moduleName) {
        for (WebElement item : findAll(ITEM)) {
            if (item.getText().trim().equalsIgnoreCase(moduleName)) {
                item.click();
                pause(1200);
                waitForSpinnerGone();
                return this;
            }
        }
        throw new AssertionError("Side menu item not found: " + moduleName);
    }

    public boolean hasActiveItem() {
        return !findAll(ACTIVE_ITEM).isEmpty();
    }

    public String activeItem() {
        List<String> items = texts(ACTIVE_ITEM);
        return items.isEmpty() ? "" : items.get(0);
    }

    public SideMenu toggle() {
        click(TOGGLE);
        pause(700);
        return this;
    }

    public int width() {
        return visible(MENU).getSize().getWidth();
    }

    public int rowCount() {
        return rows().size();
    }

    public boolean isShowingTable() {
        return isVisible(TABLE_HEADER) && rowCount() > 0;
    }

    public HeaderComponent header() {
        return new HeaderComponent(driver());
    }
}
