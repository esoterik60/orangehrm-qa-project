package orangehrm.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import orangehrm.core.BasePage;

import java.nio.file.Path;
import java.util.List;

/** Recruitment module: Candidates, Vacancies, Add Candidate and Add Vacancy. */
public class RecruitmentPage extends BasePage {

    private static final String CANDIDATES_PATH = "/web/index.php/recruitment/viewCandidates";
    private static final String VACANCIES_PATH = "/web/index.php/recruitment/viewJobVacancy";
    private static final String ADD_CANDIDATE_PATH = "/web/index.php/recruitment/addCandidate";
    private static final String ADD_VACANCY_PATH = "/web/index.php/recruitment/addJobVacancy";
    private static final String FIRST_NAME = "input[name='firstName']";
    private static final String LAST_NAME = "input[name='lastName']";
    private static final String TEXT_HINT = "input[placeholder='Type here']";
    private static final String RESUME_FILE = "input[type='file']";
    private static final String RESUME_BOX = ".oxd-file-div";
    private static final String CONSENT = ".oxd-checkbox-input";

    public RecruitmentPage(WebDriver driver) {
        super(driver);
    }

    public RecruitmentPage openCandidates() {
        goTo(CANDIDATES_PATH);
        waitForVisible(TABLE_HEADER);
        settle();
        waitForVisible(TABLE_ROW);
        return this;
    }

    public RecruitmentPage openVacancies() {
        goTo(VACANCIES_PATH);
        // The vacancy list can load slowly on the shared demo (the table header came after about 10 s),
        // so wait up to 45 s for the header or the empty state message.
        for (int second = 0; second < 45; second++) {
            if (!findAll(TABLE_HEADER).isEmpty() || bodyText().contains("No Records Found")) {
                break;
            }
            pause(1000);
        }
        waitForVisible(TABLE_HEADER);
        settle();
        waitUntil(() -> !findAll(TABLE_ROW).isEmpty() || bodyText().contains("No Records Found"),
                "vacancy rows or the No Records Found message");
        return this;
    }

    public List<String> columns() {
        return texts(TABLE_TH);
    }

    public RecruitmentPage openAddCandidate() {
        goTo(ADD_CANDIDATE_PATH);
        waitForVisible(FIRST_NAME);
        waitForSpinnerGone();
        pause(700);
        return this;
    }

    public RecruitmentPage fillCandidate(String firstName, String lastName, String email) {
        setValue(FIRST_NAME, firstName);
        setValue(LAST_NAME, lastName);
        if (email != null && !email.isEmpty()) {
            setValue(findAll(TEXT_HINT).get(0), email);
        }
        pause(300);
        return this;
    }

    public RecruitmentPage attachResume(Path file) {
        findAll(RESUME_FILE).get(0).sendKeys(file.toAbsolutePath().toString());
        pause(1300);
        return this;
    }

    public String resumeBoxText() {
        return text(RESUME_BOX).replaceAll("\\s+", " ");
    }

    public int fieldErrorCount() {
        return findAll(FIELD_ERROR).size();
    }

    public RecruitmentPage acceptConsent() {
        click(CONSENT);
        pause(300);
        return this;
    }

    public RecruitmentPage submit() {
        clickFormSubmit();
        pause(600);
        return this;
    }

    /** Saves a candidate and waits for the candidate profile page (/recruitment/addCandidate/{id}). */
    public RecruitmentPage saveCandidate() {
        clickFormSubmit();
        waitForUrl("recruitment/addCandidate/");
        waitForSpinnerGone();
        pause(1000);
        return this;
    }

    public boolean isListed(String fullName) {
        for (List<String> row : rows()) {
            if (row.stream().anyMatch(cell -> cell.contains(fullName))) {
                return true;
            }
        }
        return false;
    }

    /** Deletes the candidate row that shows the given full name. */
    public RecruitmentPage deleteCandidate(String fullName) {
        for (WebElement card : findAll(TABLE_ROW)) {
            if (card.getText().contains(fullName)) {
                List<WebElement> buttons = card.findElements(By.tagName("button"));
                buttons.get(buttons.size() - 1).click();
                clickButton("Yes, Delete");
                waitForToast("Successfully Deleted");
                settle();
                return this;
            }
        }
        throw new AssertionError("Candidate not found for delete: " + fullName);
    }

    public RecruitmentPage openAddVacancy() {
        goTo(ADD_VACANCY_PATH);
        waitForVisible(".oxd-form");
        waitForSpinnerGone();
        pause(700);
        return this;
    }
}
