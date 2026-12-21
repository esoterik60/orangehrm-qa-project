package orangehrm.pages;

import org.openqa.selenium.WebDriver;
import orangehrm.core.BasePage;

public class DirectoryPage extends BasePage {

    private static final String PATH = "/web/index.php/directory/viewDirectory";
    private static final String NAME_HINT = "input[placeholder='Type for hints...']";
    private static final String CARD = ".orangehrm-directory-card";

    public DirectoryPage(WebDriver driver) {
        super(driver);
    }

    public DirectoryPage open() {
        goTo(PATH);
        waitForVisible(NAME_HINT);
        waitForSpinnerGone();
        pause(700);
        return this;
    }

    public DirectoryPage typeName(String name) {
        type(NAME_HINT, name);
        pause(1000);
        return this;
    }

    public DirectoryPage search() {
        clickButton("Search");
        pause(1500);
        waitForSpinnerGone();
        return this;
    }

    public int cardCount() {
        return findAll(CARD).size();
    }
}
