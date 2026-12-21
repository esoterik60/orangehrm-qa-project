package orangehrm.tests;

import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.DashboardPage;
import orangehrm.pages.HeaderComponent;
import orangehrm.pages.LoginPage;
import orangehrm.pages.SideMenu;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertTrue;

public class NavigationTests extends BaseTest {

    private static final List<String> MODULES = List.of("Admin", "PIM", "Leave", "Time", "Recruitment", "My Info",
            "Performance", "Dashboard", "Directory", "Maintenance", "Claim", "Buzz");

    private static final List<String> WIDGETS = List.of("Time at Work", "My Actions", "Quick Launch",
            "Buzz Latest Posts", "Employees on Leave Today", "Employee Distribution by Sub Unit",
            "Employee Distribution by Location");

    @Test(description = "TC-OHRM-015 Verify that the Dashboard shows all seven widgets")
    public void tc015_dashboardShowsAllWidgets() {
        DashboardPage dashboard = loginAsAdmin();
        assertEquals(dashboard.breadcrumb(), "Dashboard");
        assertEquals(dashboard.widgetTitles(), WIDGETS);
    }

    @Test(description = "TC-OHRM-016 Verify that the side menu lists all twelve modules")
    public void tc016_sideMenuListsAllModules() {
        DashboardPage dashboard = loginAsAdmin();
        assertEquals(dashboard.sideMenu().items(), MODULES);
    }

    @Test(description = "TC-OHRM-017 Verify that every side menu item opens its module and becomes active")
    public void tc017_everyMenuItemOpensItsModule() {
        loginAsAdmin();
        Map<String, String> expectedPaths = new LinkedHashMap<>();
        expectedPaths.put("Admin", "admin/viewSystemUsers");
        expectedPaths.put("PIM", "pim/viewEmployeeList");
        expectedPaths.put("Leave", "leave/viewLeaveList");
        expectedPaths.put("Time", "time/viewEmployeeTimesheet");
        expectedPaths.put("Recruitment", "recruitment/viewCandidates");
        expectedPaths.put("My Info", "pim/viewPersonalDetails");
        expectedPaths.put("Performance", "performance/searchEvaluatePerformanceReview");
        expectedPaths.put("Dashboard", "dashboard/index");
        expectedPaths.put("Directory", "directory/viewDirectory");
        expectedPaths.put("Claim", "claim/");
        expectedPaths.put("Buzz", "buzz/viewBuzz");
        expectedPaths.put("Maintenance", "maintenance/");

        SideMenu menu = sideMenu();
        for (Map.Entry<String, String> entry : expectedPaths.entrySet()) {
            menu.openModule(entry.getKey());
            waitUntil(() -> menu.currentUrl().contains(entry.getValue()),
                    entry.getKey() + " to open " + entry.getValue() + " but was " + menu.currentUrl());
            if (!entry.getKey().equals("Maintenance")) {
                // The highlight renders with the new page, so wait for it before the check.
                waitUntil(() -> menu.activeItem().equals(entry.getKey()),
                        entry.getKey() + " to be highlighted as active, but active was '" + menu.activeItem() + "'");
                assertTrue(menu.hasActiveItem(), entry.getKey() + " must be highlighted as active");
                assertEquals(menu.activeItem(), entry.getKey());
            }
        }
    }

    @Test(description = "TC-OHRM-018 Verify the items of the user dropdown in the top bar")
    public void tc018_userDropdownShowsAllItems() {
        loginAsAdmin();
        HeaderComponent header = header().openUserMenu();
        assertTrue(header.hasMenuItem("About"), "About must be listed");
        assertTrue(header.hasMenuItem("Support"), "Support must be listed");
        assertTrue(header.hasMenuItem("Change Password"), "Change Password must be listed");
        assertTrue(header.hasMenuItem("Logout"), "Logout must be listed");
        assertEquals(header.userMenuItems(), List.of("About", "Support", "Change Password", "Logout"));
    }

    @Test(groups = "known-defect", description = "TC-OHRM-019 Verify that the user dropdown closes when the "
            + "profile icon is clicked again - open defect BUG-OHRM-002")
    public void tc019_userDropdownTogglesClosedOnSecondClick() {
        loginAsAdmin();
        HeaderComponent header = header().openUserMenu();
        assertTrue(header.isUserMenuOpen(), "The dropdown must open on the first click");
        header.clickProfileIcon();
        assertFalse(header.isUserMenuOpen(),
                "BUG-OHRM-002: clicking the profile icon again does not close the user dropdown; "
                        + "it stays open until the user clicks outside of it");
    }

    @Test(description = "TC-OHRM-020 Verify that the user dropdown closes on an outside click")
    public void tc020_userDropdownClosesOnOutsideClick() {
        loginAsAdmin();
        HeaderComponent header = header().openUserMenu();
        assertTrue(header.isUserMenuOpen(), "The dropdown must open on the first click");
        header.clickOutside();
        assertFalse(header.isUserMenuOpen(), "The dropdown must close when the user clicks outside of it");
    }

    @Test(description = "TC-OHRM-021 Verify that the side menu can be collapsed and expanded")
    public void tc021_sideMenuCollapsesAndExpands() {
        loginAsAdmin();
        SideMenu menu = sideMenu();
        int expandedWidth = menu.width();
        assertTrue(expandedWidth > 200, "Expanded menu width: " + expandedWidth);
        menu.toggle();
        int collapsedWidth = menu.width();
        assertTrue(collapsedWidth < 120, "Collapsed menu width: " + collapsedWidth);
        menu.toggle();
        assertTrue(menu.width() > 200, "The menu must return to its expanded width");
    }

    @Test(description = "TC-OHRM-022 Verify that a browser refresh keeps the user on a deep-linked page")
    public void tc022_refreshKeepsDeepLinkedPage() {
        loginAsAdmin();
        SideMenu menu = sideMenu().openModule("My Info");
        waitUntil(() -> menu.currentUrl().contains("pim/viewPersonalDetails"), menu.currentUrl());
        menu.reload();
        pause(2500);
        waitUntil(() -> menu.bodyText().contains("Personal Details"), "My Info page after a refresh");
        assertTrue(menu.currentUrl().contains("pim/viewPersonalDetails"), menu.currentUrl());
    }

    @Test(description = "TC-OHRM-023 Verify that an unknown route shows the 404 page")
    public void tc023_unknownRouteShows404Page() {
        loginAsAdmin();
        LoginPage page = loginPage().openPath("/web/index.php/thisDoesNotExist");
        waitUntil(() -> page.bodyText().contains("404"), "404 message on an unknown route");
        assertTrue(page.bodyText().contains("HTTP ERROR 404"), page.bodyText());
    }
}
