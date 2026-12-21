# -*- coding: utf-8 -*-
"""Single source of truth for the OrangeHRM manual-testing documents.

Requirements, scenarios, test cases and defects live here, so the Word and Excel files always
agree with each other and with the automated suite in src/test/java.
"""

PROJECT = {
    "name": "OrangeHRM OS 5.9.1 (Open Source Demo)",
    "url": "https://opensource-demo.orangehrmlive.com",
    "application": "OrangeHRM - Human Resource Management web application",
    "version": "5.9.1",
    "account": "Admin / admin123",
    "author": "Jovan Vojinovic",
    "role": "QA Engineer",
    "date": "21.12.2026",
    "cycle": "Cycle 1",
    "environment": "Windows 11 / Google Chrome 159 / 1400 x 900 / "
                   "https://opensource-demo.orangehrmlive.com",
}

# --------------------------------------------------------------------------------------------
# Functional requirements: (id, module, requirement, priority)
# --------------------------------------------------------------------------------------------
REQUIREMENTS = [
    # Login
    ("FR-LGN-01", "Login", "The login page shows the Username field, the Password field, the Login button, "
                           "the 'Forgot your password?' link and a footer with the product version.", "High"),
    ("FR-LGN-02", "Login", "Valid credentials (Admin / admin123) open the Dashboard with breadcrumb 'Dashboard'.",
     "High"),
    ("FR-LGN-03", "Login", "The login form can be submitted with the Login button or with the Enter key.", "Medium"),
    ("FR-LGN-04", "Login", "A wrong password or an unknown username shows the alert 'Invalid credentials' "
                           "and the user stays on the login page.", "High"),
    ("FR-LGN-05", "Login", "An empty Username, an empty Password, or both empty show 'Required' under each empty "
                           "field and no session is created.", "High"),
    ("FR-LGN-06", "Login", "The username is compared exactly: leading or trailing spaces are not trimmed and "
                           "the login is rejected.", "Medium"),
    ("FR-LGN-07", "Login", "The password input masks typed characters (type = password).", "Medium"),
    ("FR-LGN-08", "Login", "'Forgot your password?' opens the Reset Password form. Submitting a username leads to "
                           "a result page with a message.", "Medium"),
    ("FR-LGN-09", "Login", "The demo login page publishes the demo account hint (Username : Admin, "
                           "Password : admin123).", "Low"),
    # Session
    ("FR-SES-01", "Session", "A protected module URL cannot be opened without a session; the user is redirected to "
                             "the login page.", "High"),
    ("FR-SES-02", "Session", "Logout from the user dropdown ends the session and returns the user to the login page.",
     "High"),
    ("FR-SES-03", "Session", "After logout the browser Back button must not show protected data again; the user must "
                             "see the login page.", "High"),
    # Dashboard & Navigation
    ("FR-DSH-01", "Dashboard", "The Dashboard shows seven widgets: Time at Work, My Actions, Quick Launch, "
                               "Buzz Latest Posts, Employees on Leave Today, Employee Distribution by Sub Unit and "
                               "Employee Distribution by Location.", "Medium"),
    ("FR-NAV-01", "Navigation", "The side menu lists twelve modules: Admin, PIM, Leave, Time, Recruitment, My Info, "
                                "Performance, Dashboard, Directory, Maintenance, Claim and Buzz.", "High"),
    ("FR-NAV-02", "Navigation", "Selecting a module in the side menu opens that module and highlights the item as "
                                "active.", "High"),
    ("FR-NAV-03", "Navigation", "The user dropdown in the top bar opens on click and shows About, Support, "
                                "Change Password and Logout.", "Medium"),
    ("FR-NAV-04", "Navigation", "The user dropdown closes when the profile icon is clicked again and when the user "
                                "clicks outside of the menu.", "Low"),
    ("FR-NAV-05", "Navigation", "The side menu can be collapsed and expanded again with its toggle button.", "Low"),
    ("FR-NAV-06", "Navigation", "A browser refresh keeps the user on the current deep-linked page.", "Medium"),
    ("FR-NAV-07", "Navigation", "An unknown route shows the 404 error page.", "Low"),
    # Admin
    ("FR-ADM-01", "Admin", "Admin > User Management loads with the tabs User Management, Job, Organization, "
                           "Qualifications, Nationalities, Corporate Branding and Configuration, the Reset, Search "
                           "and Add buttons, and a table of system users.", "High"),
    ("FR-ADM-02", "Admin", "The users table shows Username, User Role, Employee Name, Status and Actions. "
                           "Filtering by User Role returns only matching users; Reset clears the filter and "
                           "restores the list.", "Medium"),
    ("FR-ADM-03", "Admin", "The Add User form requires User Role, Employee Name, Status, Username, Password and "
                           "Confirm Password. An empty submit shows 'Required' and saves nothing.", "High"),
    ("FR-ADM-04", "Admin", "The username must be unique. An existing username shows 'Already exists'; the check "
                           "ignores letter case (admin equals Admin).", "High"),
    ("FR-ADM-05", "Admin", "The password must have at least 7 characters. A weaker password shows "
                           "'Should have at least 7 characters'.", "Medium"),
    ("FR-ADM-06", "Admin", "Confirm Password must equal Password. A mismatch shows 'Passwords do not match'.", "High"),
    ("FR-ADM-07", "Admin", "A username made of spaces only is rejected with 'Required'.", "Medium"),
    ("FR-ADM-08", "Admin", "When Confirm Password is empty it shows 'Required', not 'Passwords do not match'.", "Low"),
    # PIM
    ("FR-PIM-01", "PIM", "PIM opens the Employee List with the search form, the Add, Reset and Search buttons, the "
                         "columns Id, First (& Middle) Name, Last Name, Job Title, Employment Status, Sub Unit, "
                         "Supervisor and Actions, and a record counter.", "High"),
    ("FR-PIM-02", "PIM", "The Employee List is paginated; page 2 shows different records than page 1.", "Medium"),
    ("FR-PIM-03", "PIM", "Clicking the First Name column header sorts the list from A to Z.", "Medium"),
    ("FR-PIM-04", "PIM", "A search without matches shows 'No Records Found'. Reset clears the search fields and "
                         "restores the full list.", "Medium"),
    ("FR-PIM-05", "PIM", "Add Employee requires First Name and Last Name. Empty or whitespace-only values show "
                         "'Required' and the employee is not saved.", "High"),
    ("FR-PIM-06", "PIM", "The Employee Id must be unique. A duplicate shows 'Employee Id already exists'.", "High"),
    ("FR-PIM-07", "PIM", "A valid employee is saved, opens on the Personal Details page, appears in the Employee "
                         "List and can be deleted again.", "High"),
    ("FR-PIM-08", "PIM", "My Info > Personal Details rejects an empty First Name with 'Required' and keeps the "
                         "stored value.", "High"),
    # Leave
    ("FR-LVE-01", "Leave", "Leave shows the tabs Apply, My Leave, Entitlements, Reports, Configure, Leave List and "
                           "Assign Leave. Leave List shows the columns Date, Employee Name, Leave Type, Leave "
                           "Balance (Days), Number of Days, Status, Comments and Actions.", "High"),
    ("FR-LVE-02", "Leave", "Leave List rejects a To Date earlier than the From Date with "
                           "'To date should be after from date'.", "Medium"),
    ("FR-LVE-03", "Leave", "Leave List rejects an invalid date value with "
                           "'Should be a valid date in yyyy-dd-mm format'.", "Medium"),
    ("FR-LVE-04", "Leave", "Apply Leave shows 'No Leave Types with Leave Balance' when the logged-in user has no "
                           "leave balance.", "Medium"),
    ("FR-LVE-05", "Leave", "Assign Leave requires Employee Name, Leave Type, From Date and To Date; an empty submit "
                           "shows 'Required' for each field.", "High"),
    ("FR-LVE-06", "Leave", "Assign Leave loads the leave types and the leave balance of the chosen employee.", "Medium"),
    # Time
    ("FR-TIM-01", "Time", "Time > Timesheets shows the tabs Timesheets, Attendance, Reports and Project Info, the "
                          "pending timesheets table with Employee Name, Timesheet Period and Actions, and a View "
                          "button per row.", "Medium"),
    ("FR-TIM-02", "Time", "View opens the employee timesheet with the heading 'Timesheet for ...', the timesheet "
                          "period and the project activity columns.", "Medium"),
    ("FR-TIM-03", "Time", "Time > Attendance > Employee Records lists attendance records and includes the "
                          "Total Duration (Hours) column.", "Medium"),
    ("FR-TIM-04", "Time", "The Attendance, Reports and Project Info tabs open My Attendance Records, Project Report "
                          "and Customers pages.", "Low"),
    # Recruitment
    ("FR-REC-01", "Recruitment", "Recruitment > Candidates shows the filters, the Add and Search buttons and the "
                                 "columns Vacancy, Candidate, Hiring Manager, Date of Application, Status and "
                                 "Actions with a record counter.", "High"),
    ("FR-REC-02", "Recruitment", "Recruitment > Vacancies shows the columns Vacancy, Job Title, Hiring Manager, "
                                 "Status and Actions, the Add and Search buttons and a list of vacancies.", "High"),
    ("FR-REC-03", "Recruitment", "Add Candidate requires First Name, Last Name and Email; an empty submit shows "
                                 "'Required' and saves nothing.", "High"),
    ("FR-REC-04", "Recruitment", "The candidate Email must have a valid format, otherwise the form shows "
                                 "'Expected format: admin@example.com'.", "High"),
    ("FR-REC-05", "Recruitment", "The Resume upload accepts .docx, .doc, .odt, .pdf, .rtf and .txt up to 1 MB. "
                                 "Other file types show 'File type not allowed'.", "High"),
    ("FR-REC-06", "Recruitment", "Add Vacancy requires Vacancy Name, Job Title and Hiring Manager; an empty submit "
                                 "shows 'Required' and saves nothing.", "Medium"),
    ("FR-REC-07", "Recruitment", "A valid candidate with the consent checkbox is saved to a candidate profile, "
                                 "appears in the Candidates list and can be deleted.", "High"),
    # My Info
    ("FR-MYI-01", "My Info", "My Info shows Personal Details and the section tabs Personal Details, Contact "
                             "Details, Emergency Contacts, Dependents, Immigration, Job, Salary, Report-to, "
                             "Qualifications and Memberships.", "Medium"),
    ("FR-MYI-02", "My Info", "Contact Details validates the email format: an invalid Work Email shows "
                             "'Expected format: admin@example.com' and is not saved.", "High"),
    ("FR-MYI-03", "My Info", "Contact Details shows the address, phone and email fields (Street 1, City, Country, "
                             "Home, Mobile, Work, Work Email, Other Email).", "Medium"),
    ("FR-MYI-04", "My Info", "Update Password shows the title, the logged-in username and three masked password "
                             "fields (Current Password, Password, Confirm Password).", "Medium"),
    ("FR-MYI-05", "My Info", "Update Password requires all three fields. A mismatch shows 'Passwords do not match'. "
                             "An empty Confirm Password shows 'Required', not 'Passwords do not match'.", "High"),
    # Directory
    ("FR-DIR-01", "Directory", "The Directory lists employees with cards when Search is used without criteria.",
     "Medium"),
    ("FR-DIR-02", "Directory", "The Directory accepts only names picked from the suggestion list; other text shows "
                               "'Invalid'.", "Low"),
    # Performance
    ("FR-PER-01", "Performance", "Performance shows the tabs Configure, Manage Reviews, My Trackers and Employee "
                                 "Trackers; the tracker pages load their lists.", "Medium"),
    # Claim
    ("FR-CLM-01", "Claim", "Claim shows the tabs Configuration, Submit Claim, My Claims, Employee Claims and Assign "
                           "Claim. My Claims shows its filters (Reference Id, Event Name, Status, dates).", "Medium"),
    ("FR-CLM-02", "Claim", "Submit Claim shows the Event and Currency lists, Remarks and the Cancel and Create "
                           "buttons.", "Medium"),
    # Buzz
    ("FR-BUZ-01", "Buzz", "Buzz shows the post box, the Post and Share Photos buttons and the 'Most Recent Posts' "
                          "feed.", "Low"),
    # Maintenance
    ("FR-MNT-01", "Maintenance", "Maintenance asks for password confirmation (Cancel / Confirm); Cancel returns to "
                                 "the Dashboard.", "Low"),
]

NON_FUNCTIONAL = [
    ("NFR-01", "Usability", "Validation messages are shown directly under the field they belong to; successful "
                            "actions show a toast (Success / Successfully Saved / Successfully Updated).",
     "Manual review of the forms"),
    ("NFR-02", "Performance", "A module page loads within 5 seconds on a normal broadband connection.",
     "Observed page loads during manual and automated execution"),
    ("NFR-03", "Security", "Protected pages require an authenticated session and logout ends access to them, "
                           "including through the browser history.", "TC-OHRM-012 to TC-OHRM-014"),
    ("NFR-04", "Compatibility", "The application works in desktop Google Chrome at 1400 x 900 without horizontal "
                                "scrolling of the main forms.", "Manual and automated execution in Chrome 159"),
    ("NFR-05", "Data validation", "Inputs are validated in the browser for required values, format and uniqueness "
                                  "before data is sent.", "Negative test cases in every module"),
    ("NFR-06", "Observability", "The product version and the copyright are shown in the page footer.",
     "TC-OHRM-001"),
    ("NFR-07", "Environment", "The public demo is a shared sandbox with real test data from other users; "
                              "outgoing e-mail (SMTP) is disabled, so password reset mails are not sent.",
     "Environment constraint, documented in the test plan"),
]

# --------------------------------------------------------------------------------------------
# Scenarios: (id, module, name, requirement ids, test case ids)
# --------------------------------------------------------------------------------------------
SCENARIOS = [
    ("TS-OHRM-001", "Login", "Login with valid credentials",
     ["FR-LGN-01", "FR-LGN-02", "FR-LGN-03", "FR-LGN-07"],
     ["TC-OHRM-001", "TC-OHRM-002", "TC-OHRM-003", "TC-OHRM-010"]),
    ("TS-OHRM-002", "Login", "Login with invalid credentials",
     ["FR-LGN-04", "FR-LGN-06"], ["TC-OHRM-004", "TC-OHRM-005", "TC-OHRM-009"]),
    ("TS-OHRM-003", "Login", "Login field validation", ["FR-LGN-05"],
     ["TC-OHRM-006", "TC-OHRM-007", "TC-OHRM-008"]),
    ("TS-OHRM-004", "Login", "Password reset entry and demo hint", ["FR-LGN-08", "FR-LGN-09"],
     ["TC-OHRM-011"]),
    ("TS-OHRM-005", "Session", "Session protection, logout and browser Back after logout",
     ["FR-SES-01", "FR-SES-02", "FR-SES-03"],
     ["TC-OHRM-012", "TC-OHRM-013", "TC-OHRM-014"]),
    ("TS-OHRM-006", "Dashboard & Navigation", "Dashboard widgets", ["FR-DSH-01"], ["TC-OHRM-015"]),
    ("TS-OHRM-007", "Dashboard & Navigation", "Side menu content, navigation and collapse",
     ["FR-NAV-01", "FR-NAV-02", "FR-NAV-05"],
     ["TC-OHRM-016", "TC-OHRM-017", "TC-OHRM-021"]),
    ("TS-OHRM-008", "Dashboard & Navigation", "User dropdown behaviour", ["FR-NAV-03", "FR-NAV-04"],
     ["TC-OHRM-018", "TC-OHRM-019", "TC-OHRM-020"]),
    ("TS-OHRM-009", "Dashboard & Navigation", "Refresh on a deep link and unknown routes",
     ["FR-NAV-06", "FR-NAV-07"], ["TC-OHRM-022", "TC-OHRM-023"]),
    ("TS-OHRM-010", "Admin", "User Management page, table, filter and reset",
     ["FR-ADM-01", "FR-ADM-02"],
     ["TC-OHRM-024", "TC-OHRM-025", "TC-OHRM-026", "TC-OHRM-027"]),
    ("TS-OHRM-011", "Admin", "Add User form validation (required, unique, strength, match)",
     ["FR-ADM-03", "FR-ADM-04", "FR-ADM-05", "FR-ADM-06", "FR-ADM-07", "FR-ADM-08"],
     ["TC-OHRM-028", "TC-OHRM-029", "TC-OHRM-030", "TC-OHRM-031", "TC-OHRM-032", "TC-OHRM-033",
      "TC-OHRM-034"]),
    ("TS-OHRM-012", "PIM", "Employee List: content, paging, sorting, search and reset",
     ["FR-PIM-01", "FR-PIM-02", "FR-PIM-03", "FR-PIM-04"],
     ["TC-OHRM-035", "TC-OHRM-036", "TC-OHRM-037", "TC-OHRM-038", "TC-OHRM-039"]),
    ("TS-OHRM-013", "PIM", "Add Employee validation, save and delete",
     ["FR-PIM-05", "FR-PIM-06", "FR-PIM-07"],
     ["TC-OHRM-040", "TC-OHRM-041", "TC-OHRM-042", "TC-OHRM-043"]),
    ("TS-OHRM-014", "My Info", "Personal Details and required First Name",
     ["FR-PIM-08", "FR-MYI-01"], ["TC-OHRM-044", "TC-OHRM-063"]),
    ("TS-OHRM-015", "Leave", "Leave module content and Leave List date validation",
     ["FR-LVE-01", "FR-LVE-02", "FR-LVE-03"],
     ["TC-OHRM-045", "TC-OHRM-046", "TC-OHRM-047"]),
    ("TS-OHRM-016", "Leave", "Apply Leave without balance and Assign Leave validation",
     ["FR-LVE-04", "FR-LVE-05", "FR-LVE-06"],
     ["TC-OHRM-048", "TC-OHRM-049", "TC-OHRM-050"]),
    ("TS-OHRM-017", "Time", "Timesheets, timesheet view, attendance records and tabs",
     ["FR-TIM-01", "FR-TIM-02", "FR-TIM-03", "FR-TIM-04"],
     ["TC-OHRM-051", "TC-OHRM-052", "TC-OHRM-053", "TC-OHRM-054"]),
    ("TS-OHRM-018", "Recruitment", "Candidates, vacancies, Add Candidate and Add Vacancy validation",
     ["FR-REC-01", "FR-REC-02", "FR-REC-03", "FR-REC-04", "FR-REC-05", "FR-REC-06", "FR-REC-07"],
     ["TC-OHRM-055", "TC-OHRM-056", "TC-OHRM-057", "TC-OHRM-058", "TC-OHRM-059", "TC-OHRM-060",
      "TC-OHRM-061", "TC-OHRM-062"]),
    ("TS-OHRM-019", "My Info", "Contact Details validation and Update Password form",
     ["FR-MYI-02", "FR-MYI-03", "FR-MYI-04", "FR-MYI-05"],
     ["TC-OHRM-064", "TC-OHRM-065", "TC-OHRM-066", "TC-OHRM-067", "TC-OHRM-068"]),
    ("TS-OHRM-020", "Other modules", "Directory, Performance, Claim, Buzz and Maintenance",
     ["FR-DIR-01", "FR-DIR-02", "FR-PER-01", "FR-CLM-01", "FR-CLM-02", "FR-BUZ-01", "FR-MNT-01"],
     ["TC-OHRM-069", "TC-OHRM-070", "TC-OHRM-071", "TC-OHRM-072", "TC-OHRM-073", "TC-OHRM-074",
      "TC-OHRM-075"]),
]

# --------------------------------------------------------------------------------------------
# Test cases
# Each case: id, module, scenario, title, precondition, priority, steps [(step, data, expected)],
#            actual, status, bug, comment, image, automated
# --------------------------------------------------------------------------------------------
LOGIN_PRE = "User is on the OrangeHRM login page"
ADMIN_PRE = "User is logged in as Admin / admin123"


def tc(case_id, module, scenario, title, precondition, priority, steps, actual, status="Pass",
       bug=None, comment=None, image=None, automated=None):
    normalized = []
    for step in steps:
        if len(step) == 2:
            normalized.append((step[0], "-", step[1]))
        else:
            normalized.append(tuple(step))
    return {
        "id": case_id, "module": module, "scenario": scenario, "title": title,
        "precondition": precondition, "priority": priority, "steps": normalized, "actual": actual,
        "status": status, "bug": bug, "comment": comment, "image": image, "automated": automated,
    }


TEST_CASES = [
    # ---------------- Login ----------------
    tc("TC-OHRM-001", "Login", "TS-OHRM-001",
       "Verify that the OrangeHRM login page loads and shows all required elements",
       "None (not logged in)", "High",
       [("Open the login page in Google Chrome", "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
         "Login page opens; tab title is OrangeHRM"),
        ("Check the form fields and buttons", "-",
         "Username and Password fields and the Login button are visible"),
        ("Check the link, the demo hint and the footer", "-",
         "Forgot your password? link is visible; demo hint shows Username : Admin and Password : admin123; footer "
         "shows OrangeHRM OS 5.9.1 and the copyright")],
       "Page loads with all listed elements; title OrangeHRM, footer OrangeHRM OS 5.9.1, demo hint visible.",
       automated="LoginTests#tc001_loginPageShowsAllRequiredElements"),
    tc("TC-OHRM-002", "Login", "TS-OHRM-001", "Verify that a user can log in with valid credentials",
       LOGIN_PRE, "High",
       [("Enter the username and the password", "Admin / admin123"),
        ("Click the Login button", "-",
         "URL ends with /dashboard/index; breadcrumb shows Dashboard")],
       "Login succeeds and the Dashboard opens.",
       automated="LoginTests#tc002_loginWithValidCredentials"),
    tc("TC-OHRM-003", "Login", "TS-OHRM-001", "Verify that the Enter key submits the login form",
       LOGIN_PRE, "Medium",
       [("Enter the username and the password", "Admin / admin123"),
        ("Press Enter in the Password field", "-", "Login succeeds and the Dashboard opens")],
       "Enter key submits the form and the Dashboard opens.",
       automated="LoginTests#tc003_enterKeySubmitsLoginForm"),
    tc("TC-OHRM-004", "Login", "TS-OHRM-002", "Verify the error message for a wrong password",
       LOGIN_PRE, "High",
       [("Enter username Admin and a wrong password", "Admin / wrong_password"),
        ("Click the Login button", "-", "Alert 'Invalid credentials' is shown; URL still contains auth/login")],
       "Alert 'Invalid credentials' shown; the user stays on the login page.",
       automated="LoginTests#tc004_wrongPasswordShowsError"),
    tc("TC-OHRM-005", "Login", "TS-OHRM-002", "Verify the error message for an unknown username",
       LOGIN_PRE, "High",
       [("Enter an unknown username and the admin password", "no_such_user_qa / admin123"),
        ("Click the Login button", "-", "Alert 'Invalid credentials' is shown; user stays on the login page")],
       "Alert 'Invalid credentials' shown; the user stays on the login page.",
       automated="LoginTests#tc005_unknownUsernameShowsError"),
    tc("TC-OHRM-006", "Login", "TS-OHRM-003", "Verify validation when only the username field is empty",
       LOGIN_PRE, "High",
       [("Leave Username empty and enter the password", "(empty) / admin123"),
        ("Click the Login button", "-", "Message 'Required' is shown under Username; no session is created")],
       "One 'Required' message under Username; the user stays on the login page.",
       automated="LoginTests#tc006_emptyUsernameShowsRequired"),
    tc("TC-OHRM-007", "Login", "TS-OHRM-003", "Verify validation when only the password field is empty",
       LOGIN_PRE, "High",
       [("Enter the username and leave Password empty", "Admin / (empty)"),
        ("Click the Login button", "-", "Message 'Required' is shown under Password; no session is created")],
       "One 'Required' message under Password; the user stays on the login page.",
       automated="LoginTests#tc007_emptyPasswordShowsRequired"),
    tc("TC-OHRM-008", "Login", "TS-OHRM-003", "Verify validation when both login fields are empty",
       LOGIN_PRE, "Medium",
       [("Leave both fields empty", "(empty) / (empty)"),
        ("Click the Login button", "-",
         "Two 'Required' messages are shown; no alert 'Invalid credentials'; no session is created")],
       "Two 'Required' messages shown; the user stays on the login page.",
       automated="LoginTests#tc008_bothFieldsEmptyBlockLogin"),
    tc("TC-OHRM-009", "Login", "TS-OHRM-002", "Verify that a username with leading and trailing spaces is rejected",
       LOGIN_PRE, "Medium",
       [("Enter the username with spaces and the valid password", "' Admin ' / admin123"),
        ("Click the Login button", "-", "Alert 'Invalid credentials'; user stays on the login page")],
       "Alert 'Invalid credentials' shown; spaces are not trimmed.",
       automated="LoginTests#tc009_usernameWithSpacesIsRejected"),
    tc("TC-OHRM-010", "Login", "TS-OHRM-001", "Verify that the password input is masked",
       LOGIN_PRE, "Medium",
       [("Type a password into the Password field", "admin123"),
        ("Inspect the field type", "-", "Characters are masked; input type is password")],
       "Password characters are masked; type = password.",
       automated="LoginTests#tc010_passwordFieldMasksInput"),
    tc("TC-OHRM-011", "Login", "TS-OHRM-004", "Verify that Forgot your password? opens the reset form",
       LOGIN_PRE, "Medium",
       [("Click the link 'Forgot your password?'", "-", "Reset Password form opens with Username, Cancel and "
                                                         "Reset Password"),
        ("Submit the username Admin", "Admin",
         "A result page opens with a message about the reset link (the demo has SMTP disabled, so the link is "
         "not sent)")],
       "Reset form opens; submitting Admin leads to the result page 'Reset password link was not sent' (SMTP is "
       "off on the public demo).",
       comment="Environment limitation: outgoing e-mail is disabled on the demo. The reset form and the result "
               "page work as designed.",
       automated="LoginTests#tc011_forgotPasswordOpensResetForm"),
    # ---------------- Session ----------------
    tc("TC-OHRM-012", "Session", "TS-OHRM-005", "Verify that a protected page cannot be opened without a session",
       "User is not logged in", "High",
       [("Open the PIM employee list URL directly",
         "https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList",
         "User is redirected to /auth/login"),
        ("Check the page content", "-", "The login form is shown; no employee data is visible")],
       "Redirect to the login page; no module content is shown.",
       automated="SessionTests#tc012_protectedPageRequiresLogin"),
    tc("TC-OHRM-013", "Session", "TS-OHRM-005", "Verify that Logout ends the session and protected URLs need a new login",
       ADMIN_PRE, "High",
       [("Open the user dropdown and click Logout", "-", "User returns to the login page"),
        ("Open the dashboard URL directly", "/web/index.php/dashboard/index",
         "User is redirected to the login page")],
       "Logout returns to the login page; a direct dashboard request redirects to login.",
       automated="SessionTests#tc013_logoutEndsSession"),
    tc("TC-OHRM-014", "Session", "TS-OHRM-005",
       "Verify that the browser Back button does not show protected data after logout",
       ADMIN_PRE, "High",
       [("Open PIM > Employee List and note the records", "-", "Employee list shows records (e.g. 50 rows on page 1)"),
        ("Click Logout in the user dropdown", "-", "Login page is shown"),
        ("Press the browser Back button", "-",
         "Login page is shown; no employee data is visible without a new login")],
       "FAIL: the browser restores /pim/viewEmployeeList from its cache and shows 50 employee rows without a new "
       "login. A new menu click or a new tab redirects to login, but the cached data stays readable.",
       status="Fail", bug="BUG-OHRM-001",
       comment="Security defect: cached protected data is readable after logout.",
       image="BUG-OHRM-001-After_Logout_Back_Shows_Employee_List.png",
       automated="SessionTests#tc014_backAfterLogoutDoesNotShowProtectedPage"),
    # ---------------- Dashboard & Navigation ----------------
    tc("TC-OHRM-015", "Dashboard & Navigation", "TS-OHRM-006", "Verify that the Dashboard shows all seven widgets",
       ADMIN_PRE, "Medium",
       [("Open Dashboard from the side menu", "-", "Breadcrumb shows Dashboard"),
        ("Read the widget titles", "-",
         "Time at Work, My Actions, Quick Launch, Buzz Latest Posts, Employees on Leave Today, Employee "
         "Distribution by Sub Unit, Employee Distribution by Location")],
       "All seven widgets are shown in the listed order.",
       automated="NavigationTests#tc015_dashboardShowsAllWidgets"),
    tc("TC-OHRM-016", "Dashboard & Navigation", "TS-OHRM-007", "Verify that the side menu lists all twelve modules",
       ADMIN_PRE, "High",
       [("Check the items of the left navigation drawer", "-",
         "Admin, PIM, Leave, Time, Recruitment, My Info, Performance, Dashboard, Directory, Maintenance, Claim, "
         "Buzz")],
       "All twelve modules are listed in the given order.",
       automated="NavigationTests#tc016_sideMenuListsAllModules"),
    tc("TC-OHRM-017", "Dashboard & Navigation", "TS-OHRM-007",
       "Verify that every side menu item opens its module and becomes active",
       ADMIN_PRE, "High",
       [("Click each of the twelve side menu items", "e.g. PIM",
         "The URL changes to the module (e.g. /pim/viewEmployeeList) and the item is highlighted as active"),
        ("Click Maintenance", "-", "The Maintenance password confirmation page opens")],
       "All twelve items open the right module; eleven items are highlighted as active (Maintenance opens its "
       "confirmation screen).",
       automated="NavigationTests#tc017_everyMenuItemOpensItsModule"),
    tc("TC-OHRM-018", "Dashboard & Navigation", "TS-OHRM-008",
       "Verify the items of the user dropdown in the top bar",
       ADMIN_PRE, "Medium",
       [("Click the user name area in the top right corner", "-",
         "Dropdown opens with About, Support, Change Password, Logout")],
       "Dropdown shows About, Support, Change Password and Logout.",
       automated="NavigationTests#tc018_userDropdownShowsAllItems"),
    tc("TC-OHRM-019", "Dashboard & Navigation", "TS-OHRM-008",
       "Verify that the user dropdown closes when the profile icon is clicked again",
       ADMIN_PRE, "Low",
       [("Click the profile icon", "-", "Dropdown opens"),
        ("Click the same profile icon again", "-", "Dropdown closes")],
       "FAIL: the dropdown stays open after the second click on the profile icon; it closes only after a click "
       "outside of the menu or on a menu item.",
       status="Fail", bug="BUG-OHRM-002",
       comment="Usability defect; reported upstream as orangehrm/orangehrm issue #1923.",
       image="BUG-OHRM-002-User_Dropdown_Stays_Open_After_Second_Click.png",
       automated="NavigationTests#tc019_userDropdownTogglesClosedOnSecondClick"),
    tc("TC-OHRM-020", "Dashboard & Navigation", "TS-OHRM-008",
       "Verify that the user dropdown closes on an outside click",
       ADMIN_PRE, "Low",
       [("Open the user dropdown", "-", "Dropdown opens"),
        ("Click outside of the menu (on the breadcrumb area)", "-", "Dropdown closes")],
       "Dropdown closes after a click outside of the menu.",
       automated="NavigationTests#tc020_userDropdownClosesOnOutsideClick"),
    tc("TC-OHRM-021", "Dashboard & Navigation", "TS-OHRM-007",
       "Verify that the side menu can be collapsed and expanded",
       ADMIN_PRE, "Low",
       [("Click the arrow button at the right edge of the side menu", "-",
         "Menu collapses to icons only (width about 83 px)"),
        ("Click the button again", "-", "Menu expands again (width about 256 px)")],
       "Menu width changes from about 256 px to 83 px and back to 256 px.",
       automated="NavigationTests#tc021_sideMenuCollapsesAndExpands"),
    tc("TC-OHRM-022", "Dashboard & Navigation", "TS-OHRM-009",
       "Verify that a browser refresh keeps the user on a deep-linked page",
       ADMIN_PRE, "Medium",
       [("Open My Info from the side menu", "-", "URL contains /pim/viewPersonalDetails/empNumber/7"),
        ("Refresh the browser", "F5", "The same page loads again with the employee data")],
       "Refresh keeps the user on the My Info Personal Details page.",
       automated="NavigationTests#tc022_refreshKeepsDeepLinkedPage"),
    tc("TC-OHRM-023", "Dashboard & Navigation", "TS-OHRM-009", "Verify that an unknown route shows the 404 page",
       ADMIN_PRE, "Low",
       [("Open a route that does not exist", "/web/index.php/thisDoesNotExist",
         "Page shows 'HTTP ERROR 404' and the page cannot be found message")],
       "404 page is shown with 'HTTP ERROR 404'.",
       automated="NavigationTests#tc023_unknownRouteShows404Page"),
    # ---------------- Admin ----------------
    tc("TC-OHRM-024", "Admin", "TS-OHRM-010",
       "Verify that Admin User Management loads with its tabs, table and buttons",
       ADMIN_PRE, "High",
       [("Open Admin from the side menu", "-", "Breadcrumb shows Admin / User Management"),
        ("Check tabs, buttons and the table", "-",
         "Tabs User Management, Job, Organization, Qualifications, Nationalities, Corporate Branding, "
         "Configuration; buttons Reset, Search, Add; user rows are listed")],
       "Page loads with all tabs, the three buttons and system user rows.",
       automated="AdminTests#tc024_userManagementPageLoads"),
    tc("TC-OHRM-025", "Admin", "TS-OHRM-010", "Verify the columns of the system users table",
       ADMIN_PRE, "Medium",
       [("Open Admin > User Management", "-", "Table header shows Username, User Role, Employee Name, Status, "
                                               "Actions"),
        ("Check the first row", "-", "Row shows username, role, employee name and status")],
       "Table shows the five expected columns and rows with four data values.",
       automated="AdminTests#tc025_userTableShowsAllColumns"),
    tc("TC-OHRM-026", "Admin", "TS-OHRM-010", "Verify that the User Role filter returns only users with the chosen role",
       ADMIN_PRE, "Medium",
       [("Select User Role Admin and click Search", "Admin", "All listed users have the role Admin")],
       "All returned rows have the role Admin.",
       automated="AdminTests#tc026_filterByRole"),
    tc("TC-OHRM-027", "Admin", "TS-OHRM-010", "Verify that Reset clears the filters and restores the user list",
       ADMIN_PRE, "Medium",
       [("Filter by User Role Admin", "Admin", "Filtered list is shown"),
        ("Click Reset", "-", "User Role shows '-- Select --' and the complete user list is back")],
       "Reset clears the role filter and restores the default user list.",
       automated="AdminTests#tc027_resetClearsFilters"),
    tc("TC-OHRM-028", "Admin", "TS-OHRM-011",
       "Verify that the Add User form blocks an empty submit and marks required fields",
       ADMIN_PRE, "High",
       [("Open Admin > Add User", "-", "Add User form opens"),
        ("Click Save without any data", "-",
         "Required messages for User Role, Employee Name, Status, Username and Password; form stays open; nothing "
         "is saved")],
       "Form stays open; Required messages are shown for the empty required fields; no toast 'Successfully Saved'.",
       automated="AdminTests#tc028_addUserEmptySubmitBlocked"),
    tc("TC-OHRM-029", "Admin", "TS-OHRM-011",
       "Verify that Confirm Password shows Required on an empty Add User form",
       ADMIN_PRE, "Low",
       [("Open Admin > Add User", "-", "Add User form opens"),
        ("Click Save without any data", "-", "Confirm Password shows 'Required'")],
       "FAIL: Confirm Password shows 'Passwords do not match' although both password fields are empty and "
       "Password already shows 'Required'.",
       status="Fail", bug="BUG-OHRM-003",
       comment="Wrong validation message on an empty form; also visible on My Info > Update Password (TC-OHRM-066).",
       image="BUG-OHRM-003-Passwords_Do_Not_Match_On_Empty_Add_User_Form.png",
       automated="AdminTests#tc029_addUserEmptyConfirmPasswordShowsRequired"),
    tc("TC-OHRM-030", "Admin", "TS-OHRM-011", "Verify that an existing username cannot be used for a new user",
       ADMIN_PRE, "High",
       [("Open Admin > Add User", "-", "Form opens"),
        ("Fill the form with User Role ESS, an employee from the list, Status Enabled, Username Admin and a valid "
         "password twice, then click Save", "Username: Admin",
         "Username shows 'Already exists'; the form stays open; no user is saved")],
       "Error 'Already exists' is shown under Username; nothing is saved.",
       automated="AdminTests#tc030_existingUsernameIsRejected"),
    tc("TC-OHRM-031", "Admin", "TS-OHRM-011", "Verify that a weak password is rejected on the Add User form",
       ADMIN_PRE, "Medium",
       [("Open Admin > Add User and fill all fields", "-", "Form is filled"),
        ("Use the password 123 in both password fields and click Save", "Password: 123",
         "Password shows 'Should have at least 7 characters'; no user is saved")],
       "Error 'Should have at least 7 characters' is shown under Password; nothing is saved.",
       automated="AdminTests#tc031_weakPasswordIsRejected"),
    tc("TC-OHRM-032", "Admin", "TS-OHRM-011", "Verify that mismatched passwords are rejected on the Add User form",
       ADMIN_PRE, "High",
       [("Open Admin > Add User and fill all fields", "-", "Form is filled"),
        ("Enter two different passwords and click Save", "QaPass12345! / QaPass12346!",
         "Confirm Password shows 'Passwords do not match'; no user is saved")],
       "Error 'Passwords do not match' is shown under Confirm Password; nothing is saved.",
       automated="AdminTests#tc032_mismatchedPasswordsAreRejected"),
    tc("TC-OHRM-033", "Admin", "TS-OHRM-011", "Verify that a username made of spaces only is rejected",
       ADMIN_PRE, "Medium",
       [("Open Admin > Add User and fill all fields except Username", "-", "Form is filled"),
        ("Type three spaces as Username and click Save", "Username: '   '",
         "Username shows 'Required'; no user is saved")],
       "Error 'Required' is shown under Username; nothing is saved.",
       automated="AdminTests#tc033_usernameWithSpacesOnlyIsRejected"),
    tc("TC-OHRM-034", "Admin", "TS-OHRM-011", "Verify that the existing username check ignores letter case",
       ADMIN_PRE, "Medium",
       [("Open Admin > Add User and fill all fields", "-", "Form is filled"),
        ("Use the username 'admin' (lower case) and click Save", "Username: admin",
         "Username shows 'Already exists' because the user Admin already exists; no user is saved")],
       "Error 'Already exists' is shown under Username; nothing is saved.",
       automated="AdminTests#tc034_existingUsernameCheckIsCaseInsensitive"),
    # ---------------- PIM ----------------
    tc("TC-OHRM-035", "PIM", "TS-OHRM-012",
       "Verify that the PIM Employee List loads with search form, table and Add button",
       ADMIN_PRE, "High",
       [("Open PIM from the side menu", "-", "Breadcrumb PIM; Employee List is active"),
        ("Check the search form, buttons and the table", "-",
         "Employee Information form; Add, Reset and Search buttons; columns Id, First (& Middle) Name, Last Name, "
         "Job Title, Employment Status, Sub Unit, Supervisor, Actions; '(N) Records Found'")],
       "Employee List loads with the form, buttons, eight columns, the record counter and rows.",
       automated="PimTests#tc035_employeeListLoads"),
    tc("TC-OHRM-036", "PIM", "TS-OHRM-012", "Verify that the Employee List paging shows different records on page 2",
       ADMIN_PRE, "Medium",
       [("Open PIM > Employee List and note the first Id", "-", "First row Id is noted"),
        ("Click page 2 below the table", "Page 2", "Page 2 loads and starts with a different record")],
       "Page 2 loads with different records than page 1.",
       comment="Data dependency: paging needs more than 50 records. Executed on the 115-record demo state: Pass. "
               "The automated test skips itself when the demo lists a single page (after the demo data reset).",
       automated="PimTests#tc036_pagingShowsDifferentRecords"),
    tc("TC-OHRM-037", "PIM", "TS-OHRM-012", "Verify that sorting by First Name orders the list from A to Z",
       ADMIN_PRE, "Medium",
       [("Open PIM > Employee List", "-", "List is shown"),
        ("Click the column header First (& Middle) Name", "-", "The listed names are sorted A to Z "
                                                              "(case-insensitive)")],
       "The listed names are sorted A to Z.",
       automated="PimTests#tc037_sortByFirstNameAscending"),
    tc("TC-OHRM-038", "PIM", "TS-OHRM-012", "Verify that Reset clears the search and restores the employee list",
       ADMIN_PRE, "Medium",
       [("Search for a name that does not exist", "ZzQaNoSuchEmployee9", "'No Records Found' is shown"),
        ("Click Reset", "-", "Employee Name field is empty and the full list is back")],
       "Reset clears the field and restores the list (50 rows on page 1).",
       automated="PimTests#tc038_resetClearsSearch"),
    tc("TC-OHRM-039", "PIM", "TS-OHRM-012", "Verify the message when the employee search finds no records",
       ADMIN_PRE, "Medium",
       [("Open PIM > Employee List", "-", "List is shown"),
        ("Search for an unknown name", "ZzQaNoSuchEmployee9", "Table shows 'No Records Found' and no rows")],
       "'No Records Found' is shown and the table has no rows.",
       automated="PimTests#tc039_searchWithNoMatchShowsNoRecords"),
    tc("TC-OHRM-040", "PIM", "TS-OHRM-013", "Verify that the Add Employee form blocks an empty submit",
       ADMIN_PRE, "High",
       [("Open PIM > Add Employee", "-", "Add Employee form opens"),
        ("Click Save without any data", "-", "First Name and Last Name show 'Required'; form stays open")],
       "Two 'Required' messages; form stays open; nothing is saved.",
       automated="PimTests#tc040_addEmployeeEmptySubmitBlocked"),
    tc("TC-OHRM-041", "PIM", "TS-OHRM-013", "Verify that names made of spaces only are rejected on Add Employee",
       ADMIN_PRE, "Medium",
       [("Open PIM > Add Employee", "-", "Add Employee form opens"),
        ("Enter three spaces in First Name and Last Name and click Save", "'   ' / '   '",
         "First Name and Last Name show 'Required'; nothing is saved")],
       "Two 'Required' messages; form stays open; nothing is saved.",
       automated="PimTests#tc041_addEmployeeSpacesOnlyNamesRejected"),
    tc("TC-OHRM-042", "PIM", "TS-OHRM-013", "Verify that a duplicate Employee Id is rejected on Add Employee",
       ADMIN_PRE, "High",
       [("Open PIM > Employee List and note an existing Id", "e.g. the Id of the first row", "Existing Id is noted"),
        ("Open Add Employee, enter names, replace the auto Id with the existing Id and click Save",
         "Existing Id", "Employee Id shows 'Employee Id already exists'; nothing is saved")],
       "Error 'Employee Id already exists' under Employee Id; form stays open; nothing is saved.",
       automated="PimTests#tc042_duplicateEmployeeIdRejected"),
    tc("TC-OHRM-043", "PIM", "TS-OHRM-013", "Verify that a new employee can be saved, found in the list and deleted",
       ADMIN_PRE, "High",
       [("Open PIM > Add Employee, enter First Name QaAuto and Last Name Tester<number>, click Save", "QaAuto / Tester",
         "Personal Details page of the new employee opens with the full name and the employee number"),
        ("Open PIM > Employee List, search for the full name", "QaAuto Tester",
         "The new employee is listed with the auto-generated number"),
        ("Delete the test employee (trash icon, confirm 'Yes, Delete')", "-",
         "Toast 'Successfully Deleted'; a new search shows 'No Records Found'")],
       "Employee saved, listed and deleted; the test data is removed after the test.",
       comment="The test creates a record and deletes it again, so the shared demo data stays clean.",
       automated="PimTests#tc043_addAndDeleteEmployee"),
    tc("TC-OHRM-044", "PIM", "TS-OHRM-014", "Verify that My Info rejects an empty First Name and keeps the stored value",
       ADMIN_PRE, "High",
       [("Open My Info > Personal Details", "-", "Personal Details form shows the stored first name"),
        ("Clear First Name and click Save", "(empty)", "First Name shows 'Required'; value is not saved"),
        ("Refresh the page", "F5", "The stored first name is unchanged")],
       "'Required' is shown; after refresh the original first name is still stored.",
       automated="PimTests#tc044_myInfoEmptyFirstNameRejected"),
    # ---------------- Leave ----------------
    tc("TC-OHRM-045", "Leave", "TS-OHRM-015", "Verify that the Leave module shows its tabs, the Leave List table and My Leave",
       ADMIN_PRE, "High",
       [("Open Leave from the side menu", "-",
         "Tabs Apply, My Leave, Entitlements, Reports, Configure, Leave List, Assign Leave; columns Date, Employee "
         "Name, Leave Type, Leave Balance (Days), Number of Days, Status, Comments, Actions"),
        ("Open My Leave tab", "-", "My Leave List page loads with its filters")],
       "Tabs and columns match the list; My Leave List page loads.",
       automated="LeaveTests#tc045_leaveModuleLoads"),
    tc("TC-OHRM-046", "Leave", "TS-OHRM-015", "Verify that Leave List rejects a To date that is before the From date",
       ADMIN_PRE, "Medium",
       [("Open Leave > Leave List", "-", "Leave List filters are shown"),
        ("Enter From Date 2027-20-12 and To Date 2027-10-12, click Search", "From: 2027-20-12, To: 2027-10-12",
         "Message 'To date should be after from date' is shown")],
       "Error 'To date should be after from date' is shown.",
       automated="LeaveTests#tc046_toDateBeforeFromDateIsRejected"),
    tc("TC-OHRM-047", "Leave", "TS-OHRM-015", "Verify that Leave List rejects an invalid date format",
       ADMIN_PRE, "Medium",
       [("Open Leave > Leave List", "-", "Leave List filters are shown"),
        ("Enter an invalid From Date 2027-20-122027-10-12 and click Search", "From: 2027-20-122027-10-12",
         "Message 'Should be a valid date in yyyy-dd-mm format' is shown")],
       "Error 'Should be a valid date in yyyy-dd-mm format' is shown.",
       comment="The demo date format is yyyy-dd-mm (confirmed by the Date of Application default value).",
       automated="LeaveTests#tc047_invalidDateFormatIsRejected"),
    tc("TC-OHRM-048", "Leave", "TS-OHRM-016",
       "Verify the Apply Leave page state: empty state message without balance, or the apply form with balance",
       ADMIN_PRE, "Medium",
       [("Open Leave > Apply", "-",
         "Page shows 'No Leave Types with Leave Balance', or the Apply Leave form with Leave Type, Leave Balance, "
         "From Date, To Date and Apply")],
       "No balance: the message 'No Leave Types with Leave Balance' is shown. With a balance: the form is shown "
       "with 'Leave Balance 0.00 Day(s)' or the current balance.",
       comment="Data condition of the shared demo: the Admin employee had no leave entitlement during the manual "
               "cycle (0.00 Day(s)); the demo later showed the Apply Leave form. The automated test accepts both "
               "states.",
       automated="LeaveTests#tc048_applyLeavePageState"),
    tc("TC-OHRM-049", "Leave", "TS-OHRM-016", "Verify that Assign Leave blocks an empty submit with Required errors",
       ADMIN_PRE, "High",
       [("Open Leave > Assign Leave", "-", "Assign Leave form opens"),
        ("Click Assign without any data", "-",
         "Employee Name, Leave Type, From Date and To Date show 'Required'; form stays open")],
       "Four 'Required' messages; form stays open; nothing is assigned.",
       automated="LeaveTests#tc049_assignLeaveEmptySubmitBlocked"),
    tc("TC-OHRM-050", "Leave", "TS-OHRM-016", "Verify that Assign Leave loads the leave types and balance for an employee",
       ADMIN_PRE, "Medium",
       [("Open Leave > Assign Leave", "-", "Assign Leave form opens"),
        ("Pick an employee from the Employee Name suggestions", "Any employee, e.g. the first suggestion",
         "Leave Balance in Day(s) is shown"),
        ("Open the Leave Type list and select CAN - Vacation", "CAN - Vacation",
         "List offers at least ten leave types including CAN - Vacation; the selection is accepted")],
       "Balance is shown (e.g. 0.00 Day(s)); the Leave Type list has 15 entries and CAN - Vacation can be selected.",
       automated="LeaveTests#tc050_assignLeaveShowsLeaveTypesAndBalance"),
    # ---------------- Time ----------------
    tc("TC-OHRM-051", "Time", "TS-OHRM-017", "Verify that Time > Timesheets loads with tabs, columns and View buttons",
       ADMIN_PRE, "Medium",
       [("Open Time from the side menu", "-",
         "Tabs Timesheets, Attendance, Reports, Project Info; columns Employee Name, Timesheet Period, Actions"),
        ("Check the pending timesheets section", "-",
         "'Timesheets Pending Action' with a record counter and a View button for every row")],
       "Tabs, columns, record counter and View buttons are shown.",
       automated="TimeTests#tc051_timesheetsPageLoads"),
    tc("TC-OHRM-052", "Time", "TS-OHRM-017", "Verify that a timesheet can be opened for an employee",
       ADMIN_PRE, "Medium",
       [("Open Time > Timesheets", "-", "Pending timesheets are listed"),
        ("Click View on the first row", "View", "Timesheet opens with 'Timesheet for ...', Timesheet Period and "
                                                 "Project Activity columns")],
       "Timesheet page opens with the heading, period and activity columns.",
       automated="TimeTests#tc052_timesheetOpens"),
    tc("TC-OHRM-053", "Time", "TS-OHRM-017",
       "Verify that Time > Attendance > Employee Records loads with attendance rows",
       ADMIN_PRE, "Medium",
       [("Open the URL /web/index.php/attendance/viewAttendanceRecord", "-",
         "'Employee Attendance Records' form and table with Total Duration (Hours) column and rows")],
       "Attendance page loads with the expected heading, column and records.",
       automated="TimeTests#tc053_attendanceRecordsLoad"),
    tc("TC-OHRM-054", "Time", "TS-OHRM-017",
       "Verify that the Attendance, Reports and Project Info tabs open their pages",
       ADMIN_PRE, "Low",
       [("Timesheets > Attendance tab > My Records", "-", "My Attendance Records page loads"),
        ("Timesheets > Reports tab > Project Reports", "-", "Project Report criteria page loads"),
        ("Timesheets > Project Info tab > Customers", "-", "Customers page loads with a record counter")],
       "All three tab entries open their own pages.",
       automated="TimeTests#tc054_timeTabsOpenTheirPages"),
    # ---------------- Recruitment ----------------
    tc("TC-OHRM-055", "Recruitment", "TS-OHRM-018",
       "Verify that Recruitment > Candidates loads with columns and Add button",
       ADMIN_PRE, "High",
       [("Open Recruitment from the side menu", "-",
         "Columns Vacancy, Candidate, Hiring Manager, Date of Application, Status, Actions; buttons Add and Search; "
         "'(N) Records Found'; candidate rows are listed")],
       "Candidates page loads with the six columns, buttons, counter and rows.",
       automated="RecruitmentTests#tc055_candidatesPageLoads"),
    tc("TC-OHRM-056", "Recruitment", "TS-OHRM-018",
       "Verify that Recruitment > Vacancies loads with columns and Add button",
       ADMIN_PRE, "High",
       [("Open Recruitment > Vacancies tab", "-",
         "Columns Vacancy, Job Title, Hiring Manager, Status, Actions; buttons Add and Search; the vacancy "
         "list or the 'No Records Found' empty state (the clean demo data has no vacancy)")],
       "Vacancies page loads with the five columns and buttons; vacancy rows or the 'No Records Found' message.",
       automated="RecruitmentTests#tc056_vacanciesPageLoads"),
    tc("TC-OHRM-057", "Recruitment", "TS-OHRM-018",
       "Verify that Add Candidate blocks an empty submit with Required errors",
       ADMIN_PRE, "High",
       [("Open Recruitment > Add Candidate", "-", "Add Candidate form opens"),
        ("Click Save without any data", "-", "First Name, Last Name and Email show 'Required'; form stays open")],
       "Three 'Required' messages; form stays open; nothing is saved.",
       automated="RecruitmentTests#tc057_addCandidateEmptySubmitBlocked"),
    tc("TC-OHRM-058", "Recruitment", "TS-OHRM-018",
       "Verify that an invalid email format is rejected on Add Candidate",
       ADMIN_PRE, "High",
       [("Open Recruitment > Add Candidate and fill First Name QA and Last Name CandidateBadMail", "-", "Names are "
                                                                                                    "entered"),
        ("Enter 'not-an-email' as Email and click Save", "Email: not-an-email",
         "Email shows 'Expected format: admin@example.com'; nothing is saved")],
       "Error 'Expected format: admin@example.com' under Email; nothing is saved.",
       automated="RecruitmentTests#tc058_invalidEmailIsRejected"),
    tc("TC-OHRM-059", "Recruitment", "TS-OHRM-018",
       "Verify that a disallowed resume file type is rejected on Add Candidate",
       ADMIN_PRE, "High",
       [("Open Recruitment > Add Candidate", "-", "Add Candidate form opens"),
        ("Attach a file with the extension .exe in Resume", "qa_resume_123.exe",
         "Resume shows 'File type not allowed'; the allowed list is .docx, .doc, .odt, .pdf, .rtf, .txt up to 1 MB")],
       "Error 'File type not allowed' is shown under Resume.",
       automated="RecruitmentTests#tc059_disallowedResumeTypeIsRejected"),
    tc("TC-OHRM-060", "Recruitment", "TS-OHRM-018",
       "Verify that an allowed txt resume is accepted on Add Candidate",
       ADMIN_PRE, "Medium",
       [("Open Recruitment > Add Candidate", "-", "Add Candidate form opens"),
        ("Attach a file with the extension .txt in Resume", "qa_resume_123.txt",
         "The chosen file name is shown next to Browse; no error is shown")],
       "The chosen .txt file name is shown next to Browse and no error appears.",
       automated="RecruitmentTests#tc060_allowedResumeTypeIsAccepted"),
    tc("TC-OHRM-061", "Recruitment", "TS-OHRM-018", "Verify that Add Vacancy blocks an empty submit with Required errors",
       ADMIN_PRE, "Medium",
       [("Open Recruitment > Vacancies > Add", "-", "Add Vacancy form opens"),
        ("Click Save without any data", "-", "Vacancy Name, Job Title and Hiring Manager show 'Required'; form "
                                              "stays open")],
       "Three 'Required' messages; form stays open; nothing is saved.",
       automated="RecruitmentTests#tc061_addVacancyEmptySubmitBlocked"),
    tc("TC-OHRM-062", "Recruitment", "TS-OHRM-018",
       "Verify that a candidate can be added, found in the list and deleted",
       ADMIN_PRE, "High",
       [("Open Recruitment > Add Candidate, enter First Name QaAuto, Last Name Cand<number>, a valid email, tick "
         "'Consent to keep data' and click Save", "QaAuto / Cand / qa.auto@example.com",
         "Candidate profile page opens (/recruitment/addCandidate/<id>)"),
        ("Open Candidates list", "-", "The new candidate is listed (first row)"),
        ("Delete the candidate (trash icon, confirm 'Yes, Delete')", "-",
         "Toast 'Successfully Deleted'; the candidate is no longer listed")],
       "Candidate saved, listed and deleted; the test data is removed after the test.",
       comment="The test creates a record and deletes it again, so the shared demo data stays clean.",
       automated="RecruitmentTests#tc062_addAndDeleteCandidate"),
    # ---------------- My Info ----------------
    tc("TC-OHRM-063", "My Info", "TS-OHRM-014",
       "Verify that My Info Personal Details loads the profile and all section tabs",
       ADMIN_PRE, "Medium",
       [("Open My Info from the side menu", "-",
         "Personal Details load with the employee name and the tabs Personal Details, Contact Details, Emergency "
         "Contacts, Dependents, Immigration, Job, Salary, Report-to, Qualifications, Memberships")],
       "Profile data is loaded and the ten section tabs are shown in the expected order.",
       automated="MyInfoTests#tc063_personalDetailsLoads"),
    tc("TC-OHRM-064", "My Info", "TS-OHRM-019",
       "Verify that Contact Details rejects an invalid Work Email and keeps the stored value",
       ADMIN_PRE, "High",
       [("Open My Info > Contact Details", "-", "Contact Details form shows the stored Work Email"),
        ("Replace Work Email with 'invalid-email' and click Save", "invalid-email",
         "Work Email shows 'Expected format: admin@example.com'; nothing is saved"),
        ("Refresh the page", "F5", "The stored Work Email is unchanged")],
       "Format error is shown; after refresh the original email is still stored.",
       automated="MyInfoTests#tc064_contactInvalidWorkEmailRejected"),
    tc("TC-OHRM-065", "My Info", "TS-OHRM-019",
       "Verify that Contact Details shows the address, phone and email fields",
       ADMIN_PRE, "Medium",
       [("Open My Info > Contact Details", "-",
         "Fields Street 1, City, Country, Home, Mobile, Work, Work Email and Other Email are shown")],
       "All listed fields are shown on the Contact Details form.",
       automated="MyInfoTests#tc065_contactDetailsShowsAllFields"),
    tc("TC-OHRM-066", "My Info", "TS-OHRM-019",
       "Verify that Update Password shows Required under Confirm Password on an empty form",
       ADMIN_PRE, "Low",
       [("Open /web/index.php/pim/updatePassword", "-", "Update Password form opens"),
        ("Click Save without any data", "-",
         "Current Password 'Required', Password 'Required', Confirm Password 'Required'")],
       "FAIL: Confirm Password shows 'Passwords do not match' although all three fields are empty.",
       status="Fail", bug="BUG-OHRM-003",
       comment="Same defect as TC-OHRM-029 on a second form.",
       image="BUG-OHRM-003-Passwords_Do_Not_Match_On_Empty_Update_Password_Form.png",
       automated="MyInfoTests#tc066_updatePasswordEmptyFormShowsRequired"),
    tc("TC-OHRM-067", "My Info", "TS-OHRM-019", "Verify that Update Password rejects two different new passwords",
       ADMIN_PRE, "High",
       [("Open Update Password", "-", "Update Password form opens"),
        ("Fill Current Password admin123, Password QaPass12345! and Confirm Password QaPass12346!, click Save",
         "QaPass12345! / QaPass12346!",
         "Confirm Password shows 'Passwords do not match'; the password is not changed")],
       "Error 'Passwords do not match'; the password is not changed.",
       automated="MyInfoTests#tc067_updatePasswordMismatchRejected"),
    tc("TC-OHRM-068", "My Info", "TS-OHRM-019",
       "Verify that Update Password shows the username and three masked password fields",
       ADMIN_PRE, "Medium",
       [("Open Update Password", "-",
         "Title Update Password, username Admin and three password fields (Current Password, Password, Confirm "
         "Password) of type password")],
       "Title, username Admin and three masked password fields are shown.",
       automated="MyInfoTests#tc068_updatePasswordPageElements"),
    # ---------------- Other modules ----------------
    tc("TC-OHRM-069", "Other modules", "TS-OHRM-020",
       "Verify that the Directory lists employees when Search is used without criteria",
       ADMIN_PRE, "Medium",
       [("Open Directory from the side menu", "-", "Directory form with Employee Name, Job Title and Location"),
        ("Click Search without criteria", "-", "'(N) Records Found' and employee cards are shown")],
       "Record counter and employee cards are shown (first page shows 14 cards).",
       automated="OtherModulesTests#tc069_directoryShowsEmployees"),
    tc("TC-OHRM-070", "Other modules", "TS-OHRM-020",
       "Verify that the Directory rejects a name that is not picked from the list",
       ADMIN_PRE, "Low",
       [("Open Directory", "-", "Directory form is shown"),
        ("Type the first name of an existing employee (do not pick a suggestion) and click Search", "Chris",
         "Employee Name shows 'Invalid'")],
       "Error 'Invalid' is shown under Employee Name.",
       automated="OtherModulesTests#tc070_directoryRejectsUnknownName"),
    tc("TC-OHRM-071", "Other modules", "TS-OHRM-020",
       "Verify that Performance tabs Manage Reviews, My Trackers and Employee Trackers load",
       ADMIN_PRE, "Medium",
       [("Open Performance from the side menu", "-",
         "Tabs Configure, Manage Reviews, My Trackers, Employee Trackers"),
        ("Open My Trackers", "-", "My Performance Trackers page with a record counter"),
        ("Open Employee Trackers", "-", "Employee Performance Trackers page loads")],
       "All three pages load with their titles and data.",
       automated="OtherModulesTests#tc071_performancePagesLoad"),
    tc("TC-OHRM-072", "Other modules", "TS-OHRM-020", "Verify that Claim > My Claims loads with its filters",
       ADMIN_PRE, "Medium",
       [("Open Claim from the side menu", "-",
         "Tabs Configuration, Submit Claim, My Claims, Employee Claims, Assign Claim"),
        ("Open My Claims", "-", "My Claims page shows the filters Reference Id, Event Name, Status and dates")],
       "Claim tabs and the My Claims filters are shown.",
       automated="OtherModulesTests#tc072_myClaimsPageLoads"),
    tc("TC-OHRM-073", "Other modules", "TS-OHRM-020",
       "Verify that Claim > Submit Claim loads with its fields and buttons",
       ADMIN_PRE, "Medium",
       [("Open /web/index.php/claim/submitClaim", "-",
         "Create Claim Request heading, Event and Currency lists, Remarks, buttons Cancel and Create")],
       "The claim form shows the heading, the fields and the Cancel and Create buttons.",
       automated="OtherModulesTests#tc073_submitClaimPageLoads"),
    tc("TC-OHRM-074", "Other modules", "TS-OHRM-020",
       "Verify that Buzz loads with the post box and the news feed",
       ADMIN_PRE, "Low",
       [("Open Buzz from the side menu", "-",
         "Post box, buttons Post and Share Photos, and the feed with 'Most Recent Posts' are visible")],
       "Post box, Post and Share Photos buttons and the feed are shown.",
       automated="OtherModulesTests#tc074_buzzPageLoads"),
    tc("TC-OHRM-075", "Other modules", "TS-OHRM-020",
       "Verify that Maintenance asks for confirmation and Cancel returns to Dashboard",
       ADMIN_PRE, "Low",
       [("Open Maintenance from the side menu", "-", "Password confirmation screen with Cancel and Confirm"),
        ("Click Cancel", "-", "User returns to the Dashboard")],
       "Confirmation screen is shown; Cancel returns to the Dashboard.",
       automated="OtherModulesTests#tc075_maintenanceCancelReturnsToDashboard"),
]

# --------------------------------------------------------------------------------------------
# Defects
# --------------------------------------------------------------------------------------------
BUGS = [
    {
        "id": "BUG-OHRM-001",
        "title": "After logout the browser Back button restores protected pages with employee data",
        "module": "Session", "test_case": "TC-OHRM-014",
        "severity": "High", "priority": "High",
        "environment": PROJECT["environment"],
        "steps": "1. Log in as Admin / admin123\n2. Open PIM > Employee List and wait for the table (50 rows)\n"
                 "3. Open the user dropdown and click Logout - the login page is shown\n"
                 "4. Press the browser Back button",
        "expected": "The login page stays shown (or the user is sent to the login page). No protected data is "
                    "visible without a new login.",
        "actual": "The browser restores /web/index.php/pim/viewEmployeeList from its cache and shows 50 employee "
                  "rows. The session is ended on the server (a menu click or a new tab redirects to login), but "
                  "the cached page content stays readable.",
        "status": "Open", "reported_by": PROJECT["author"], "date": PROJECT["date"],
        "attachment": "BUG-OHRM-001-After_Logout_Back_Shows_Employee_List.png",
        "extra_attachment": "BUG-OHRM-001-After_Logout_Login_Page.png",
        "notes": "Security / privacy issue. Suggested fix: send Cache-Control: no-store on authenticated pages "
                 "and re-check the session when the page is restored from the back-forward cache.",
    },
    {
        "id": "BUG-OHRM-002",
        "title": "User dropdown in the top bar does not close when the profile icon is clicked again",
        "module": "Dashboard & Navigation", "test_case": "TC-OHRM-019",
        "severity": "Minor", "priority": "Low",
        "environment": PROJECT["environment"],
        "steps": "1. Log in as Admin / admin123\n2. Click the user name / profile icon in the top right corner - "
                 "the dropdown opens (About, Support, Change Password, Logout)\n"
                 "3. Click the same profile icon again",
        "expected": "The dropdown closes, like a standard toggle menu.",
        "actual": "The dropdown stays open. It closes only after a click outside of the menu or on a menu item.",
        "status": "Open", "reported_by": PROJECT["author"], "date": PROJECT["date"],
        "attachment": "BUG-OHRM-002-User_Dropdown_Stays_Open_After_Second_Click.png",
        "extra_attachment": None,
        "notes": "Usability defect. Also reported in the upstream project as orangehrm/orangehrm issue #1923.",
    },
    {
        "id": "BUG-OHRM-003",
        "title": "'Passwords do not match' is shown under Confirm Password when the password form is empty",
        "module": "Admin / My Info", "test_case": "TC-OHRM-029, TC-OHRM-066",
        "severity": "Minor", "priority": "Low",
        "environment": PROJECT["environment"],
        "steps": "1. Log in as Admin / admin123\n2. Open Admin > User Management > Add (or /web/index.php/pim/"
                 "updatePassword)\n3. Click Save without typing anything",
        "expected": "Every empty required field, including Confirm Password, shows 'Required'.",
        "actual": "Confirm Password shows 'Passwords do not match' although both password fields are empty. The "
                  "Password field itself correctly shows 'Required'.",
        "status": "Open", "reported_by": PROJECT["author"], "date": PROJECT["date"],
        "attachment": "BUG-OHRM-003-Passwords_Do_Not_Match_On_Empty_Add_User_Form.png",
        "extra_attachment": "BUG-OHRM-003-Passwords_Do_Not_Match_On_Empty_Update_Password_Form.png",
        "notes": "Wrong validation message shown on two forms with the same component. Suggested fix: check the "
                 "required rule before the match rule for Confirm Password.",
    },
]


# --------------------------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------------------------
MODULES = []
for _t in TEST_CASES:
    if _t["module"] not in MODULES:
        MODULES.append(_t["module"])


def module_summary():
    rows = []
    for module in MODULES:
        cases = [t for t in TEST_CASES if t["module"] == module]
        passed = sum(1 for t in cases if t["status"] == "Pass")
        failed = sum(1 for t in cases if t["status"] == "Fail")
        blocked = sum(1 for t in cases if t["status"] == "Blocked")
        automated = sum(1 for t in cases if t["automated"])
        rows.append({
            "module": module, "cases": len(cases), "passed": passed, "failed": failed, "blocked": blocked,
            "pass_rate": round(100.0 * passed / len(cases), 1) if cases else 0.0, "automated": automated,
        })
    return rows


def totals():
    cases = len(TEST_CASES)
    passed = sum(1 for t in TEST_CASES if t["status"] == "Pass")
    failed = sum(1 for t in TEST_CASES if t["status"] == "Fail")
    blocked = sum(1 for t in TEST_CASES if t["status"] == "Blocked")
    automated = sum(1 for t in TEST_CASES if t["automated"])
    return {
        "cases": cases, "passed": passed, "failed": failed, "blocked": blocked,
        "pass_rate": round(100.0 * passed / cases, 1), "automated": automated,
        "requirements": len(REQUIREMENTS), "nfr": len(NON_FUNCTIONAL), "scenarios": len(SCENARIOS),
        "defects": len(BUGS),
    }


if __name__ == "__main__":
    print(totals())
    for row in module_summary():
        print(row)
