package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.util.List;

/** Top bar: breadcrumb, user dropdown (About, Support, Change Password, Logout) and its toggle. */
public class HeaderComponent extends BasePage {

    private static final String USER_TAB = ".oxd-userdropdown-tab";
    private static final String USER_MENU = ".oxd-dropdown-menu";
    private static final String USER_MENU_ITEM = ".oxd-dropdown-menu li a";
    private static final String BREADCRUMB = ".oxd-topbar-header-breadcrumb";
    private static final String USER_NAME = ".oxd-userdropdown-name";

    public HeaderComponent(WebDriver driver) {
        super(driver);
    }

    public HeaderComponent openUserMenu() {
        click(USER_TAB);
        waitForVisible(USER_MENU);
        return this;
    }

    public boolean isUserMenuOpen() {
        return isVisible(USER_MENU);
    }

    /** Clicks the profile icon again while the dropdown is already open (BUG-OHRM-002 check). */
    public HeaderComponent clickProfileIcon() {
        click(USER_TAB);
        pause(600);
        return this;
    }

    public HeaderComponent clickOutside() {
        click(BREADCRUMB);
        pause(600);
        return this;
    }

    public List<String> userMenuItems() {
        return texts(USER_MENU_ITEM);
    }

    public boolean hasMenuItem(String label) {
        return userMenuItems().contains(label);
    }

    public String breadcrumb() {
        return text(BREADCRUMB).replaceAll("\\s+", " ");
    }

    public String userName() {
        return text(USER_NAME);
    }

    public LoginPage logout() {
        if (!isUserMenuOpen()) {
            openUserMenu();
        }
        for (WebElement item : findAll(USER_MENU_ITEM)) {
            if (item.getText().trim().equals("Logout")) {
                item.click();
                break;
            }
        }
        waitForUrl("auth/login");
        waitForVisible("input[name='username']");
        return new LoginPage(driver());
    }
}
