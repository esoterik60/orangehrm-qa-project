package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.ClaimPage;
import orangehrm.pages.DirectoryPage;
import orangehrm.pages.PerformancePage;

import java.util.List;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertTrue;

public class OtherModulesTests extends BaseTest {

    @Test(description = "TC-OHRM-069 Verify that the Directory lists employees when Search is used without criteria")
    public void tc069_directoryShowsEmployees() {
        loginAsAdmin();
        DirectoryPage directory = directoryPage().open().search();
        waitUntil(() -> directory.bodyText().contains("Records Found"), "directory results");
        assertTrue(directory.recordsText().contains("Records Found"), "Records text: " + directory.recordsText());
        assertTrue(directory.cardCount() > 0, "Employee cards must be shown");
    }

    @Test(description = "TC-OHRM-070 Verify that the Directory rejects a name that is not picked from the list")
    public void tc070_directoryRejectsUnknownName() {
        loginAsAdmin();
        String hint = pimPage().openList().rows().get(0).get(1);
        DirectoryPage directory = directoryPage().open().typeName(hint).search();
        List<String> errors = directory.fieldErrors();
        assertTrue(errors.contains("Invalid"), "Directory must show Invalid for an unknown employee: " + errors);
    }

    @Test(description = "TC-OHRM-071 Verify that Performance tabs Manage Reviews, My Trackers and Employee Trackers load")
    public void tc071_performancePagesLoad() {
        loginAsAdmin();
        PerformancePage page = performancePage().openManageReviews();
        assertTrue(page.tabs().containsAll(List.of("Configure", "Manage Reviews", "My Trackers", "Employee Trackers")),
                "Tabs: " + page.tabs());
        page.clickTab("My Trackers");
        waitUntil(() -> page.currentUrl().contains("viewMyPerformanceTrackerList"), page.currentUrl());
        assertTrue(page.bodyText().contains("My Performance Trackers"), "My Trackers page must load");

        page.clickTab("Employee Trackers");
        waitUntil(() -> page.currentUrl().contains("viewEmployeePerformanceTrackerList"), page.currentUrl());
        assertTrue(page.bodyText().contains("Employee Performance Trackers"), "Employee Trackers page must load");
    }

    @Test(description = "TC-OHRM-072 Verify that Claim > My Claims loads with its filters")
    public void tc072_myClaimsPageLoads() {
        loginAsAdmin();
        ClaimPage page = claimPage().openEmployeeClaims();
        assertTrue(page.tabs().containsAll(List.of("Configuration", "Submit Claim", "My Claims",
                "Employee Claims", "Assign Claim")), "Tabs: " + page.tabs());
        page.clickTab("My Claims");
        waitUntil(() -> page.currentUrl().endsWith("/claim/viewClaim"), page.currentUrl());
        String body = page.bodyText();
        assertTrue(body.contains("My Claims") && body.contains("Reference Id") && body.contains("Event Name"),
                "My Claims filters must be shown");
    }

    @Test(description = "TC-OHRM-073 Verify that Claim > Submit Claim loads with its fields and buttons")
    public void tc073_submitClaimPageLoads() {
        loginAsAdmin();
        ClaimPage page = claimPage().openSubmitClaim();
        String body = page.bodyText();
        assertTrue(body.contains("Create Claim Request"), "The page heading must be shown");
        assertTrue(body.contains("Event") && body.contains("Currency") && body.contains("Remarks"),
                "The claim form fields must be shown");
        assertTrue(page.hasButton("Cancel") && page.hasButton("Create"), "Buttons: " + page.buttonLabels());
    }

    @Test(description = "TC-OHRM-074 Verify that Buzz loads with the post box and the news feed")
    public void tc074_buzzPageLoads() {
        loginAsAdmin();
        assertTrue(buzzPage().open().hasPostBox(), "The post box must be visible");
        assertTrue(buzzPage().hasButton("Post"), "The Post button must be visible");
        assertTrue(buzzPage().hasButton("Share Photos"), "Share Photos must be visible");
        assertTrue(buzzPage().bodyText().contains("Most Recent Posts"), "The feed must show the post filter");
    }

    @Test(description = "TC-OHRM-075 Verify that Maintenance asks for confirmation and Cancel returns to Dashboard")
    public void tc075_maintenanceCancelReturnsToDashboard() {
        loginAsAdmin();
        assertTrue(maintenancePage().open().hasConfirmDialog(),
                "The Maintenance password confirmation must show Cancel and Confirm");
        assertTrue(maintenancePage().cancel().breadcrumb().equals("Dashboard"),
                "Cancel must return to the Dashboard");
        assertEquals(maintenancePage().currentUrl().contains("dashboard/index"), true);
    }
}
