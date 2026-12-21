package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.MyInfoPage;

import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertNotEquals;
import static org.testng.Assert.assertTrue;

public class MyInfoTests extends BaseTest {

    private static final List<String> SECTION_TABS = List.of("Personal Details", "Contact Details",
            "Emergency Contacts", "Dependents", "Immigration", "Job", "Salary", "Report-to", "Qualifications",
            "Memberships");

    @Test(description = "TC-OHRM-063 Verify that My Info Personal Details loads the profile and all section tabs")
    public void tc063_personalDetailsLoads() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openPersonalDetails();
        assertFalse(info.firstNameValue().isEmpty(), "The first name must be loaded");
        assertEquals(info.sectionTabs(), SECTION_TABS);
        assertTrue(info.bodyText().contains("Personal Details"), "The Personal Details section must be shown");
    }

    @Test(description = "TC-OHRM-064 Verify that Contact Details rejects an invalid Work Email and keeps the stored value")
    public void tc064_contactInvalidWorkEmailRejected() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openContactDetails();
        info.setWorkEmail("invalid-email");
        info.saveContactDetails();
        assertEquals(info.errorUnder("Work Email"), "Expected format: admin@example.com");
        info.reloadAndWaitForWorkEmail();
        assertNotEquals(info.workEmailValue(), "invalid-email", "The invalid email must not be saved");
    }

    @Test(description = "TC-OHRM-065 Verify that Contact Details shows the address, phone and email fields")
    public void tc065_contactDetailsShowsAllFields() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openContactDetails();
        List<String> labels = info.contactFieldLabels();
        assertTrue(labels.containsAll(List.of("Street 1", "City", "Country", "Home", "Mobile", "Work",
                "Work Email", "Other Email")), "Labels: " + labels);
    }

    @Test(groups = "known-defect", description = "TC-OHRM-066 Verify that Update Password shows Required under "
            + "Confirm Password on an empty form - open defect BUG-OHRM-003")
    public void tc066_updatePasswordEmptyFormShowsRequired() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openUpdatePassword();
        info.submitPassword();
        assertEquals(info.confirmPasswordError(), "Required",
                "BUG-OHRM-003: with all password fields empty the Confirm Password field shows "
                        + "'Passwords do not match' instead of 'Required'");
    }

    @Test(description = "TC-OHRM-067 Verify that Update Password rejects two different new passwords")
    public void tc067_updatePasswordMismatchRejected() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openUpdatePassword()
                .fillPasswords("admin123", "QaPass12345!", "QaPass12346!")
                .submitPassword();
        assertEquals(info.confirmPasswordError(), "Passwords do not match");
    }

    @Test(description = "TC-OHRM-068 Verify that Update Password shows the username and three masked password fields")
    public void tc068_updatePasswordPageElements() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openUpdatePassword();
        String body = info.bodyText();
        assertTrue(body.contains("Update Password") && body.contains("Admin"),
                "The form must show the title and the logged-in username");
        assertEquals(info.passwordFieldTypes(), List.of("password", "password", "password"));
    }
}
