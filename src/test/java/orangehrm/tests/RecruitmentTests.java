package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.RecruitmentPage;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertTrue;

public class RecruitmentTests extends BaseTest {

    private static final List<String> CANDIDATE_COLUMNS = List.of("Vacancy", "Candidate", "Hiring Manager",
            "Date of Application", "Status", "Actions");
    private static final List<String> VACANCY_COLUMNS = List.of("Vacancy", "Job Title", "Hiring Manager",
            "Status", "Actions");

    @Test(description = "TC-OHRM-055 Verify that Recruitment > Candidates loads with columns and Add button")
    public void tc055_candidatesPageLoads() {
        loginAsAdmin();
        RecruitmentPage page = recruitmentPage().openCandidates();
        assertEquals(page.columns(), CANDIDATE_COLUMNS);
        assertTrue(page.hasButton("Add") && page.hasButton("Search"), "Buttons: " + page.buttonLabels());
        assertTrue(page.recordsText().contains("Records Found"), "Records text: " + page.recordsText());
        assertFalse(page.rows().isEmpty(), "Candidates must be listed");
    }

    @Test(description = "TC-OHRM-056 Verify that Recruitment > Vacancies loads with columns and Add button")
    public void tc056_vacanciesPageLoads() {
        loginAsAdmin();
        RecruitmentPage page = recruitmentPage().openVacancies();
        assertEquals(page.columns(), VACANCY_COLUMNS);
        assertTrue(page.hasButton("Add") && page.hasButton("Search"), "Buttons: " + page.buttonLabels());
        assertTrue(!page.rows().isEmpty() || page.bodyText().contains("No Records Found")
                        || page.recordsText().contains("Records Found"),
                "The page must show the vacancy list or the No Records Found empty state");
    }

    @Test(description = "TC-OHRM-057 Verify that Add Candidate blocks an empty submit with Required errors")
    public void tc057_addCandidateEmptySubmitBlocked() {
        loginAsAdmin();
        RecruitmentPage page = recruitmentPage().openAddCandidate().submit();
        assertEquals(page.fieldErrors(), List.of("Required", "Required", "Required"));
        assertTrue(page.currentUrl().contains("recruitment/addCandidate"), "The form must stay open");
    }

    @Test(description = "TC-OHRM-058 Verify that an invalid email format is rejected on Add Candidate")
    public void tc058_invalidEmailIsRejected() {
        loginAsAdmin();
        RecruitmentPage page = recruitmentPage().openAddCandidate()
                .fillCandidate("QA", "CandidateBadMail", "not-an-email")
                .submit();
        assertEquals(page.errorUnder("Email"), "Expected format: admin@example.com");
        assertTrue(page.currentUrl().contains("recruitment/addCandidate"), "The candidate must not be saved");
    }

    @Test(description = "TC-OHRM-059 Verify that a disallowed resume file type is rejected on Add Candidate")
    public void tc059_disallowedResumeTypeIsRejected() throws IOException {
        Path exe = Files.createTempFile("qa_resume_", ".exe");
        try {
            Files.write(exe, "MZ fake executable".getBytes(StandardCharsets.UTF_8));
            loginAsAdmin();
            RecruitmentPage page = recruitmentPage().openAddCandidate().attachResume(exe);
            List<String> errors = page.fieldErrors();
            assertTrue(errors.contains("File type not allowed"), "Errors: " + errors);
        } finally {
            Files.deleteIfExists(exe);
        }
    }

    @Test(description = "TC-OHRM-060 Verify that an allowed txt resume is accepted on Add Candidate")
    public void tc060_allowedResumeTypeIsAccepted() throws IOException {
        Path txt = Files.createTempFile("qa_resume_", ".txt");
        try {
            Files.write(txt, "QA resume text".getBytes(StandardCharsets.UTF_8));
            loginAsAdmin();
            RecruitmentPage page = recruitmentPage().openAddCandidate().attachResume(txt);
            assertTrue(page.resumeBoxText().contains(txt.getFileName().toString()),
                    "The chosen file must be shown: " + page.resumeBoxText());
            assertEquals(page.fieldErrorCount(), 0, "No file error is expected for a .txt resume");
        } finally {
            Files.deleteIfExists(txt);
        }
    }

    @Test(description = "TC-OHRM-061 Verify that Add Vacancy blocks an empty submit with Required errors")
    public void tc061_addVacancyEmptySubmitBlocked() {
        loginAsAdmin();
        RecruitmentPage page = recruitmentPage().openAddVacancy().submit();
        assertEquals(page.fieldErrors(), List.of("Required", "Required", "Required"));
        assertTrue(page.currentUrl().contains("recruitment/addJobVacancy"), "The form must stay open");
    }

    @Test(description = "TC-OHRM-062 Verify that a candidate can be added, found in the list and deleted")
    public void tc062_addAndDeleteCandidate() {
        String suffix = String.valueOf(System.currentTimeMillis() % 100000);
        String first = "QaAuto";
        String last = "Cand" + suffix;
        String fullName = first + " " + last;
        String email = "qa.auto." + suffix + "@example.com";
        loginAsAdmin();
        try {
            RecruitmentPage page = recruitmentPage().openAddCandidate()
                    .fillCandidate(first, last, email)
                    .acceptConsent();
            page.saveCandidate();
            assertTrue(page.currentUrl().contains("recruitment/addCandidate/"), page.currentUrl());

            RecruitmentPage list = recruitmentPage().openCandidates();
            assertTrue(list.isListed(fullName), "The new candidate must be listed: " + fullName);
            list.deleteCandidate(fullName);
        } finally {
            try {
                RecruitmentPage list = recruitmentPage().openCandidates();
                if (list.isListed(fullName)) {
                    list.deleteCandidate(fullName);
                }
            } catch (Exception e) {
                System.out.println("Cleanup of " + fullName + " failed: " + e.getMessage());
            }
        }
        RecruitmentPage afterCleanup = recruitmentPage().openCandidates();
        assertFalse(afterCleanup.isListed(fullName), "The test candidate must be removed after the test");
    }
}
