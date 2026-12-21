package orangehrm.tests;

import org.testng.SkipException;
import org.testng.annotations.Test;
import orangehrm.core.BaseTest;
import orangehrm.pages.MyInfoPage;
import orangehrm.pages.PimPage;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

import static org.testng.Assert.assertEquals;
import static org.testng.Assert.assertFalse;
import static org.testng.Assert.assertNotEquals;
import static org.testng.Assert.assertTrue;

public class PimTests extends BaseTest {

    private static final List<String> EMPLOYEE_COLUMNS = List.of("Id", "First (& Middle) Name", "Last Name",
            "Job Title", "Employment Status", "Sub Unit", "Supervisor", "Actions");

    @Test(description = "TC-OHRM-035 Verify that the PIM Employee List loads with search form, table and Add button")
    public void tc035_employeeListLoads() {
        loginAsAdmin();
        PimPage pim = pimPage().openList();
        assertEquals(pim.columns(), EMPLOYEE_COLUMNS);
        assertTrue(pim.hasButton("Add") && pim.hasButton("Search") && pim.hasButton("Reset"),
                "Buttons: " + pim.buttonLabels());
        assertTrue(pim.bodyText().contains("Employee Information"), "The search form must be shown");
        assertTrue(pim.recordsText().contains("Records Found"), "Records text: " + pim.recordsText());
        assertFalse(pim.rows().isEmpty(), "The employee table must show records");
    }

    @Test(description = "TC-OHRM-036 Verify that the Employee List paging shows different records on page 2")
    public void tc036_pagingShowsDifferentRecords() {
        loginAsAdmin();
        PimPage pim = pimPage().openList();
        if (!pim.hasButton("2")) {
            throw new SkipException("Paging is not applicable: the demo shows " + pim.rows().size()
                    + " employees on a single page (demo data was reset). TC-OHRM-036 passed on 21.12.2026 "
                    + "when the list had 115 records.");
        }
        String firstOnPageOne = pim.rows().get(0).get(0);
        pim.openPage("2");
        List<List<String>> pageTwo = pim.rows();
        assertFalse(pageTwo.isEmpty(), "Page 2 must show records");
        assertNotEquals(pageTwo.get(0).get(0), firstOnPageOne, "Page 2 must not start with the first record of page 1");
    }

    @Test(description = "TC-OHRM-037 Verify that sorting by First Name orders the list from A to Z")
    public void tc037_sortByFirstNameAscending() {
        loginAsAdmin();
        PimPage pim = pimPage().openList();
        pim.sortByFirstName();
        List<String> names = pim.firstNames(10);
        assertTrue(names.size() >= 3, "At least three rows are expected: " + names);
        // The cell shows "First (& Middle) Name". Sorting uses the first name; rows with the same first name
        // (for example "Raja" and "Raja Raja") may appear in any order, so compare the first word of each cell.
        List<String> keys = new ArrayList<>();
        for (String name : names) {
            keys.add(name.toLowerCase(Locale.ROOT).split("\\s+")[0]);
        }
        List<String> expected = new ArrayList<>(keys);
        expected.sort(String::compareTo);
        assertEquals(keys, expected, "Rows must be sorted A to Z by first name: " + names);
    }

    @Test(description = "TC-OHRM-038 Verify that Reset clears the search and restores the employee list")
    public void tc038_resetClearsSearch() {
        loginAsAdmin();
        PimPage pim = pimPage().openList();
        int before = pim.rows().size();
        assertTrue(before >= 1, "The employee list must show records");
        pim.searchByName("ZzQaNoSuchEmployee9");
        assertTrue(pim.noRecordsShown(), "No records are expected for the unknown name");
        pim.reset();
        assertEquals(pim.searchNameValue(), "", "The name filter must be cleared");
        assertTrue(pim.rows().size() >= before, "The full list must be restored: " + pim.rows().size()
                + " rows after Reset, " + before + " before the search");
    }

    @Test(description = "TC-OHRM-039 Verify the message when the employee search finds no records")
    public void tc039_searchWithNoMatchShowsNoRecords() {
        loginAsAdmin();
        PimPage pim = pimPage().openList().searchByName("ZzQaNoSuchEmployee9");
        assertTrue(pim.rows().isEmpty(), "No rows are expected");
        assertTrue(pim.noRecordsShown(), "No Records Found must be shown");
    }

    @Test(description = "TC-OHRM-040 Verify that the Add Employee form blocks an empty submit")
    public void tc040_addEmployeeEmptySubmitBlocked() {
        loginAsAdmin();
        PimPage pim = pimPage().openAddEmployee();
        pim.submitEmployee();
        assertEquals(pim.fieldErrors(), List.of("Required", "Required"));
        assertTrue(pim.currentUrl().contains("pim/addEmployee"), "The form must stay open");
    }

    @Test(description = "TC-OHRM-041 Verify that names made of spaces only are rejected on Add Employee")
    public void tc041_addEmployeeSpacesOnlyNamesRejected() {
        loginAsAdmin();
        PimPage pim = pimPage().openAddEmployee().fillNames("   ", "   ");
        pim.submitEmployee();
        assertEquals(pim.fieldErrors(), List.of("Required", "Required"));
        assertTrue(pim.currentUrl().contains("pim/addEmployee"), "The employee must not be saved");
    }

    @Test(description = "TC-OHRM-042 Verify that a duplicate Employee Id is rejected on Add Employee")
    public void tc042_duplicateEmployeeIdRejected() {
        loginAsAdmin();
        PimPage list = pimPage().openList();
        String existingId = list.rows().get(0).get(0);
        assertFalse(existingId.isEmpty(), "An existing employee id is needed for the check");

        PimPage pim = pimPage().openAddEmployee().fillNames("QA", "DupIdTest").setEmployeeId(existingId);
        assertEquals(pim.employeeIdValue(), existingId, "The employee id field must hold the existing id");
        pim.submitEmployee();
        assertEquals(pim.errorUnder("Employee Id"), "Employee Id already exists");
        assertTrue(pim.currentUrl().contains("pim/addEmployee"), "The employee must not be saved");
    }

    @Test(description = "TC-OHRM-043 Verify that a new employee can be saved, found in the list and deleted")
    public void tc043_addAndDeleteEmployee() {
        String suffix = String.valueOf(System.currentTimeMillis() % 100000);
        String first = "QaAuto";
        String last = "Tester" + suffix;
        loginAsAdmin();
        try {
            PimPage profile = pimPage().addEmployee(first, last);
            assertTrue(profile.currentUrl().contains("viewPersonalDetails"), profile.currentUrl());
            String body = profile.bodyText();
            assertTrue(body.contains(first) && body.contains(last),
                    "The new profile must show the employee name " + first + " " + last);
            assertTrue(body.contains("Personal Details"), "The personal details section must be shown");

            PimPage list = pimPage().openList().searchByName(first + " " + last);
            assertFalse(list.rows().isEmpty(), "The new employee must be found in the list");
            assertTrue(list.bodyText().contains(first), "The row must show the first name");
        } finally {
            try {
                pimPage().deleteEmployee(first, last);
            } catch (Exception e) {
                System.out.println("Cleanup of " + first + " " + last + " failed: " + e.getMessage());
            }
        }
        PimPage afterCleanup = pimPage().openList().searchByName(first + " " + last);
        assertTrue(afterCleanup.noRecordsShown(), "The test employee must be removed after the test");
    }

    @Test(description = "TC-OHRM-044 Verify that My Info rejects an empty First Name and keeps the stored value")
    public void tc044_myInfoEmptyFirstNameRejected() {
        loginAsAdmin();
        MyInfoPage info = myInfoPage().openPersonalDetails();
        String before = info.firstNameValue();
        assertFalse(before.isEmpty(), "The stored first name must be readable");
        info.clearFirstNameAndSave();
        assertTrue(info.fieldErrors().contains("Required"), "First Name must show Required: " + info.fieldErrors());
        info.reloadAndWaitForFirstName();
        assertEquals(info.firstNameValue(), before, "The stored first name must not change");
    }
}
