package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import orangehrm.core.BasePage;

public class BuzzPage extends BasePage {

    private static final String PATH = "/web/index.php/buzz/viewBuzz";
    private static final String POST_TEXTAREA = "textarea";

    public BuzzPage(WebDriver driver) {
        super(driver);
    }

    public BuzzPage open() {
        goTo(PATH);
        waitForVisible(POST_TEXTAREA);
        waitForSpinnerGone();
        pause(800);
        return this;
    }

    public boolean hasPostBox() {
        return isVisible(POST_TEXTAREA);
    }
}
