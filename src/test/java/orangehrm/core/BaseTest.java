package orangehrm.core;

import org.openqa.selenium.TimeoutException;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.support.ui.WebDriverWait;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import orangehrm.data.Users;
import orangehrm.pages.AdminPage;
import orangehrm.pages.BuzzPage;
import orangehrm.pages.ClaimPage;
import orangehrm.pages.DashboardPage;
import orangehrm.pages.DirectoryPage;
import orangehrm.pages.HeaderComponent;
import orangehrm.pages.LeavePage;
import orangehrm.pages.LoginPage;
import orangehrm.pages.MaintenancePage;
import orangehrm.pages.MyInfoPage;
import orangehrm.pages.PerformancePage;
import orangehrm.pages.PimPage;
import orangehrm.pages.RecruitmentPage;
import orangehrm.pages.SideMenu;
import orangehrm.pages.TimePage;

import java.time.Duration;
import java.util.function.BooleanSupplier;

/**
 * One fresh browser per test, plus the login shortcut every module needs. The driver stays
 * private, so a test can only talk to the application through the page objects.
 */
public abstract class BaseTest {

    private WebDriver driver;
    private LoginPage loginPage;

    @BeforeMethod(alwaysRun = true)
    public void openBrowser() {
        ChromeOptions options = new ChromeOptions();
        if (Config.HEADLESS) {
            options.addArguments("--headless=new");
        }
        options.addArguments("--window-size=" + Config.WINDOW_WIDTH + "," + Config.WINDOW_HEIGHT);
        options.addArguments("--disable-gpu", "--no-sandbox");
        driver = new ChromeDriver(options);
        driver.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(Config.TIMEOUT_SECONDS * 3L));
        loginPage = new LoginPage(driver).open();
    }

    @AfterMethod(alwaysRun = true)
    public void closeBrowser() {
        if (driver != null) {
            driver.quit();
            driver = null;
        }
    }

    protected LoginPage loginPage() {
        return loginPage;
    }

    protected DashboardPage loginAsAdmin() {
        return loginPage.loginAs(Users.ADMIN_USERNAME, Users.ADMIN_PASSWORD);
    }

    protected HeaderComponent header() {
        return new HeaderComponent(driver);
    }

    protected SideMenu sideMenu() {
        return new SideMenu(driver);
    }

    protected AdminPage adminPage() {
        return new AdminPage(driver);
    }

    protected PimPage pimPage() {
        return new PimPage(driver);
    }

    protected MyInfoPage myInfoPage() {
        return new MyInfoPage(driver);
    }

    protected LeavePage leavePage() {
        return new LeavePage(driver);
    }

    protected TimePage timePage() {
        return new TimePage(driver);
    }

    protected RecruitmentPage recruitmentPage() {
        return new RecruitmentPage(driver);
    }

    protected DirectoryPage directoryPage() {
        return new DirectoryPage(driver);
    }

    protected PerformancePage performancePage() {
        return new PerformancePage(driver);
    }

    protected ClaimPage claimPage() {
        return new ClaimPage(driver);
    }

    protected BuzzPage buzzPage() {
        return new BuzzPage(driver);
    }

    protected MaintenancePage maintenancePage() {
        return new MaintenancePage(driver);
    }

    protected void waitUntil(BooleanSupplier condition, String description) {
        try {
            new WebDriverWait(driver, Duration.ofSeconds(Config.TIMEOUT_SECONDS))
                    .until(d -> condition.getAsBoolean());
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
}
