# -*- coding: utf-8 -*-
"""Builds the manual-testing documents (Word and Excel) for the OrangeHRM QA project.

Run from the project root:  python tools/generate_documents.py
All content comes from tools/qa_data.py, so numbers stay in one place.
"""
import os
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

import qa_data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "manual-testing")
os.makedirs(OUT, exist_ok=True)

ORANGE = "E36C09"
DARK = "1F3864"
LIGHT = "FDEADA"
GREY = "F2F2F2"
GREEN = "C6EFCE"
GREEN_TEXT = "006100"
RED = "FFC7CE"
RED_TEXT = "9C0006"
AMBER = "FFEB9C"
AMBER_TEXT = "9C6500"
THIN = "D9D9D9"

P = D.PROJECT
T = D.totals()


# ============================================================================================
# Word helpers
# ============================================================================================
def shade(element, color):
    tc_pr = element.get_or_add_tcPr() if hasattr(element, "get_or_add_tcPr") else element
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def set_cell_bg(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_end)
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0x80, 0x80, 0x80)


def new_doc(landscape=False):
    doc = Document()
    section = doc.sections[0]
    if landscape:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width, section.page_height = section.page_height, section.page_width
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)
    section.top_margin = Cm(1.6)
    section.bottom_margin = Cm(1.6)
    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(4)
    for level, size, color in (("Heading 1", 14, ORANGE), ("Heading 2", 12, DARK), ("Heading 3", 11, DARK)):
        st = styles[level]
        st.font.name = "Calibri"
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = RGBColor.from_string(color)
        st.paragraph_format.space_before = Pt(10)
        st.paragraph_format.space_after = Pt(4)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = footer.add_run("OrangeHRM QA Project  |  %s  |  %s  |  Page " % (P["author"], P["date"]))
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
    add_page_number(footer)
    return doc


def h1(doc, text):
    return doc.add_heading(text, level=1)


def h2(doc, text):
    return doc.add_heading(text, level=2)


def h3(doc, text):
    return doc.add_heading(text, level=3)


def para(doc, text, bold=False, italic=False, size=None, color=None, space_after=4):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if size:
        run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    p.paragraph_format.space_after = Pt(space_after)
    return p


def bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
    p.add_run(text)
    p.paragraph_format.space_after = Pt(2)
    return p


def table(doc, headers, rows, widths=None, font_size=8.5, header_bg=DARK, zebra=True,
          status_col=None, center_cols=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    center_cols = set(center_cols or [])
    hdr = t.rows[0].cells
    for i, text in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(font_size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_bg(hdr[i], header_bg)
    for ridx, row in enumerate(rows):
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            text = "" if value is None else str(value)
            r = p.add_run(text)
            r.font.size = Pt(font_size)
            if i in center_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if zebra and ridx % 2 == 1:
                set_cell_bg(cells[i], GREY)
            if status_col is not None and i == status_col:
                v = text.strip().lower()
                if v == "pass" or v == "open (pass)":
                    set_cell_bg(cells[i], GREEN)
                    r.font.color.rgb = RGBColor.from_string(GREEN_TEXT)
                    r.bold = True
                elif v == "fail":
                    set_cell_bg(cells[i], RED)
                    r.font.color.rgb = RGBColor.from_string(RED_TEXT)
                    r.bold = True
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    return t


def title_block(doc, title, subtitle, meta_pairs, tag=""):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(tag + "\n" if tag else "")
    r.font.size = Pt(10)
    r.bold = True
    r.font.color.rgb = RGBColor.from_string(ORANGE)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run(title)
    r2.bold = True
    r2.font.size = Pt(22)
    r2.font.color.rgb = RGBColor.from_string(DARK)
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = p3.add_run(subtitle)
    r3.font.size = Pt(11)
    r3.italic = True
    r3.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
    doc.add_paragraph()
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for k, v in meta_pairs:
        cells = t.add_row().cells
        cells[0].width = Cm(5)
        cells[1].width = Cm(11)
        p = cells[0].paragraphs[0]
        r = p.add_run(k)
        r.bold = True
        r.font.size = Pt(9)
        set_cell_bg(cells[0], LIGHT)
        p = cells[1].paragraphs[0]
        r = p.add_run(v)
        r.font.size = Pt(9)
    doc.add_paragraph()
    return t


def meta_pairs():
    return [
        ("Application", P["application"]),
        ("URL", P["url"]),
        ("Version under test", "OrangeHRM OS " + P["version"]),
        ("Demo account", P["account"]),
        ("Test cycle", P["cycle"] + " - " + P["date"]),
        ("Author", "%s, %s" % (P["author"], P["role"])),
        ("Environment", P["environment"]),
    ]


# ============================================================================================
# Excel helpers
# ============================================================================================
thin_side = Side(style="thin", color=THIN)
BORDER = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)


def xl_title(ws, row, ncols, text, bg=DARK):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(bold=True, size=13, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor=bg)
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[row].height = 26


def xl_header(ws, row, headers, bg=ORANGE):
    for i, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=i, value=h)
        c.font = Font(bold=True, color="FFFFFF", size=10)
        c.fill = PatternFill("solid", fgColor=bg)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER
    ws.row_dimensions[row].height = 30


def xl_cell(ws, row, col, value, wrap=True, bold=False, bg=None, color=None, align="left", size=9.5):
    c = ws.cell(row=row, column=col, value=value)
    c.font = Font(bold=bold, size=size, color=color)
    c.alignment = Alignment(horizontal=align, vertical="top", wrap_text=wrap)
    c.border = BORDER
    if bg:
        c.fill = PatternFill("solid", fgColor=bg)
    return c


def xl_widths(ws, widths):
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


# ============================================================================================
# 1. SRS - Software Requirements Specification (Word)
# ============================================================================================
def build_srs():
    doc = new_doc()
    title_block(doc, "SOFTWARE REQUIREMENTS SPECIFICATION",
                "OrangeHRM OS 5.9.1 - Open Source Demo", meta_pairs(),
                tag="SRS  |  VERSION 1.0")

    h1(doc, "1. Introduction")
    h2(doc, "1.1 Purpose")
    para(doc, "This Software Requirements Specification (SRS) describes what the OrangeHRM demo application must "
              "do. It is the base for the test plan, the test scenarios, the test cases and the requirement "
              "traceability matrix of this project. Every requirement has a unique ID. The same ID is reused in "
              "the scenarios, the test cases, the defects and the traceability matrix, so the coverage can be "
              "shown at any time.")
    h2(doc, "1.2 Scope")
    para(doc, "The document covers the modules of OrangeHRM OS 5.9.1 that are available to the Admin user on the "
              "public demo: Login, Session, Dashboard, Navigation, Admin (User Management), PIM (Employees), "
              "Leave, Time, Recruitment, My Info, Directory, Performance, Claim, Buzz and Maintenance. The "
              "functional requirements are listed in section 4, the non-functional requirements in section 5.")
    h2(doc, "1.3 Definitions")
    table(doc, ["Term", "Meaning"], [
        ["SRS", "Software Requirements Specification - this document"],
        ["FR", "Functional requirement - a behaviour the application must show"],
        ["NFR", "Non-functional requirement - a quality attribute (usability, security, performance)"],
        ["TS", "Test scenario - a short description of what is tested"],
        ["TC", "Test case - numbered steps, test data and expected result"],
        ["RTM", "Requirement Traceability Matrix - requirement to test case mapping"],
        ["ESS", "Employee Self Service - the role of a regular employee account"],
        ["Toast", "Small pop-up message after a successful action (e.g. Successfully Saved)"],
        ["PIM", "Personal Information Module - employee records"],
        ["SMTP", "Outgoing mail service; disabled on the public demo"],
    ], widths=[3.2, 12.8], status_col=None)
    h2(doc, "1.4 References")
    bullet(doc, "OrangeHRM Open Source Demo: " + P["url"])
    bullet(doc, "Test Plan - Test_Plan_OrangeHRM.docx")
    bullet(doc, "Test Scenarios - Test_Scenarios_OrangeHRM.docx")
    bullet(doc, "Test Cases - Test_Case_OrangeHRM.xlsx (75 cases)")
    bullet(doc, "Bug Report - Bug_Report_OrangeHRM.xlsx (3 defects)")
    bullet(doc, "Traceability Matrix - RTM_Requirement_Traceability_Matrix_OrangeHRM.docx")
    bullet(doc, "Test Summary Report - Test_Summary_Report_OrangeHRM.docx")

    h1(doc, "2. Overall description")
    h2(doc, "2.1 Product perspective")
    para(doc, "OrangeHRM is a web-based Human Resource Management (HRM) system built as a single-page application "
              "(Vue.js front end, PHP REST back end). After login the user works in a shell with a top bar "
              "(breadcrumb, help, Upgrade button, user dropdown) and a left side menu with twelve modules. Module "
              "pages load their data asynchronously and show a spinner while the request is running.")
    h2(doc, "2.2 User roles")
    table(doc, ["Role", "Description", "Used in this cycle"], [
        ["Admin", "Administrator with access to all modules, user management and configuration", "Yes - Admin / admin123"],
        ["ESS", "Employee Self Service - limited access to own data (My Info, Leave, Timesheets)",
         "Only as filter on the User Management page"],
    ], widths=[2.5, 9.0, 4.5])
    h2(doc, "2.3 Operating environment")
    bullet(doc, "Desktop Google Chrome (tested with version 159), window 1400 x 900 px.")
    bullet(doc, "Windows 11, internet connection. No mobile browsers, no other browsers in this cycle.")
    bullet(doc, "Test automation: Java 17+, Selenium WebDriver 4.55, TestNG 7.12, Maven 3.10.2.")
    h2(doc, "2.4 Constraints and assumptions of the demo")
    bullet(doc, "The public demo is a shared sandbox. Other visitors create, rename and delete records all the "
                "time and the demo was reset to clean seed data during this cycle (employee count, leave types "
                "and candidate list change during a test run). Tests read demo records at run time.")
    bullet(doc, "Outgoing e-mail (SMTP) is disabled, so the Forgot your password? flow ends with the message "
                "'Reset password link was not sent'.")
    bullet(doc, "The date inputs of the demo use the format yyyy-dd-mm (for example 2026-21-12 is 21 December 2026).")
    bullet(doc, "The Admin account is linked to an employee without leave entitlement, so Apply Leave shows "
                "'No Leave Types with Leave Balance'.")
    bullet(doc, "Automatic tests create their own records with a unique suffix and delete them again after the "
                "check.")

    h1(doc, "3. Modules in scope")
    mod_desc = {
        "Login": "Authentication, input validation, error messages, password masking, password reset entry",
        "Session": "Session protection, logout, browser history after logout",
        "Dashboard": "Dashboard widgets",
        "Navigation": "Side menu, user dropdown, collapse, refresh, unknown route",
        "Admin": "User Management: user list, filter, reset, Add User validation",
        "PIM": "Employee list, paging, sorting, search, Add Employee validation, save and delete",
        "Leave": "Leave List, date validation, Apply Leave, Assign Leave",
        "Time": "Timesheets, timesheet view, Attendance, tabs and sub-pages",
        "Recruitment": "Candidates, Vacancies, Add Candidate (incl. resume upload), Add Vacancy",
        "My Info": "Personal Details, Contact Details, Update Password",
        "Directory": "Employee directory search",
        "Performance": "Manage Reviews, My Trackers, Employee Trackers",
        "Claim": "My Claims, Submit Claim",
        "Buzz": "News feed and post box",
        "Maintenance": "Password confirmation and cancel",
    }
    counts = {}
    for rid, mod, _text, _prio in D.REQUIREMENTS:
        counts[mod] = counts.get(mod, 0) + 1
    table(doc, ["Module", "What is covered", "Functional requirements"],
          [[m, d, counts.get(m, 0)] for m, d in mod_desc.items()],
          widths=[2.6, 10.4, 3.0], center_cols=[2])

    h1(doc, "4. Functional requirements")
    para(doc, "Priority: High = must work for the main flows; Medium = important for daily work; Low = usability "
              "and edge cases. Requirement IDs are used in the RTM and in the defect report.")
    current = None
    for rid, mod, text, prio in D.REQUIREMENTS:
        if mod != current:
            current = mod
            h2(doc, "4.%d %s" % (list(mod_desc.keys()).index(mod) + 1, mod))
        table(doc, ["ID", "Requirement", "Priority"], [[rid, text, prio]],
              widths=[2.2, 11.6, 2.2], zebra=False, center_cols=[0, 2])

    h1(doc, "5. Non-functional requirements")
    table(doc, ["ID", "Category", "Requirement", "Verification"],
          [list(n) for n in D.NON_FUNCTIONAL], widths=[1.8, 2.4, 8.6, 3.2])

    h1(doc, "6. Out of scope")
    bullet(doc, "Performance and load testing, stress testing and soak testing.")
    bullet(doc, "Security penetration testing, vulnerability scanning and code review.")
    bullet(doc, "Testing of the ESS role and of Admin sub-modules other than User Management (Job, Organization, "
                "Qualifications, Nationalities, Corporate Branding, Configuration).")
    bullet(doc, "Mobile browsers, tablets, other browsers and operating systems.")
    bullet(doc, "Backup and restore, installation, upgrade (Upgrade button) and Maintenance database purge.")
    bullet(doc, "E-mail delivery, because SMTP is disabled on the public demo.")

    h1(doc, "7. Requirement coverage")
    para(doc, "All %d functional requirements are covered by at least one of the %d manual test cases; %d of them "
              "also have an automated test. The full mapping (requirement -> scenario -> test case -> automated "
              "test -> result) is in RTM_Requirement_Traceability_Matrix_OrangeHRM.docx."
         % (T["requirements"], T["cases"], T["automated"]))
    doc.save(os.path.join(OUT, "SRS_OrangeHRM.docx"))


# ============================================================================================
# 2. Test Plan (Word)
# ============================================================================================
def build_test_plan():
    doc = new_doc()
    title_block(doc, "TEST PLAN", "OrangeHRM OS 5.9.1 - Open Source Demo", meta_pairs(),
                tag="TEST PLAN  |  VERSION 1.0")

    h1(doc, "1. Introduction")
    h2(doc, "1.1 Purpose")
    para(doc, "This test plan describes the scope, the approach, the environment, the schedule and the risks of "
              "the testing cycle for the OrangeHRM demo. It covers manual testing and the automated regression "
              "suite that repeats the same checks as code.")
    h2(doc, "1.2 Scope")
    para(doc, "In scope: Login and Session, Dashboard and Navigation, Admin (User Management), PIM (Employees), "
              "Leave, Time, Recruitment, My Info, and a smoke check of Directory, Performance, Claim, Buzz and "
              "Maintenance.")
    para(doc, "Out of scope: performance and load testing, penetration testing, mobile and cross-browser testing, "
              "ESS role, Admin configuration sub-modules, e-mail delivery (SMTP is off on the demo).")
    h2(doc, "1.3 References")
    bullet(doc, "SRS_OrangeHRM.docx - %d functional and %d non-functional requirements." % (T["requirements"], T["nfr"]))
    bullet(doc, "Test_Scenarios_OrangeHRM.docx - %d scenarios." % T["scenarios"])
    bullet(doc, "Test_Case_OrangeHRM.xlsx - %d manual test cases." % T["cases"])
    bullet(doc, "Bug_Report_OrangeHRM.xlsx - %d open defects." % T["defects"])

    h1(doc, "2. Test items")
    table(doc, ["Module", "Features to test", "Priority"], [
        ["Login", "Page elements, valid and invalid login, empty fields, spaces in username, Enter key, masked "
                  "password, Forgot your password? entry", "High"],
        ["Session", "Protected URL without session, logout, browser Back after logout", "High"],
        ["Dashboard & Navigation", "Seven widgets, twelve side menu items, active highlight, user dropdown, "
                                   "collapse/expand, refresh on deep link, 404 route", "Medium"],
        ["Admin", "User Management table, filter by role, reset, Add User form validation (required, unique, "
                  "strength, match, spaces)", "High"],
        ["PIM", "Employee list, paging, sorting, search without match, reset, Add Employee validation (required, "
                "duplicate Id), save and delete employee", "High"],
        ["Leave", "Leave List columns, date validation, Apply Leave empty state, Assign Leave validation and "
                  "leave type list", "Medium"],
        ["Time", "Timesheets pending table, timesheet view, Attendance records, tab sub-pages", "Medium"],
        ["Recruitment", "Candidates and Vacancies lists, Add Candidate validation (required, email, resume type), "
                        "Add Vacancy validation, save and delete candidate", "High"],
        ["My Info", "Personal Details, empty First Name, Contact Details email validation, Update Password form",
         "High"],
        ["Other modules", "Directory search, Performance trackers, Claim pages, Buzz feed, Maintenance cancel",
         "Low"],
    ], widths=[2.8, 11.0, 2.2], center_cols=[2])

    h1(doc, "3. Test approach")
    h2(doc, "3.1 Test types")
    bullet(doc, "Smoke: every module loads and the main navigation works.")
    bullet(doc, "Functional: positive flows (login, lists, save and delete records) and negative flows "
                "(validation messages, rejected input, duplicate values).")
    bullet(doc, "UI and navigation: page elements, labels, columns, tabs, breadcrumbs, active menu item, toggles.")
    bullet(doc, "Session / security light: protected URLs without a session, logout, browser Back after logout.")
    bullet(doc, "Regression: the automated suite (75 tests) repeats the manual cases on every run.")
    bullet(doc, "Exploratory: ad-hoc probing of the forms and the demo data to find defects outside the scripted "
                "cases (this is how the three defects were found).")
    h2(doc, "3.2 Manual and automated testing")
    para(doc, "Manual testing follows the 75 test cases in Test_Case_OrangeHRM.xlsx. Each case has an ID that is "
              "reused in the automated test method name, so a manual case and its automated test can be compared "
              "one to one. The automation uses Java, Selenium WebDriver, TestNG and the Page Object Model; test "
              "data is created with a timestamp suffix and deleted again in a finally block.")
    h2(doc, "3.3 Entry criteria")
    bullet(doc, "The SRS and the test cases are written and reviewed.")
    bullet(doc, "The demo application is reachable and the Admin account works.")
    bullet(doc, "The automated project compiles (mvnw test-compile).")
    h2(doc, "3.4 Exit criteria")
    bullet(doc, "All planned test cases are executed; no case is blocked.")
    bullet(doc, "All High severity defects are reported with steps, evidence and requirement link.")
    bullet(doc, "Every functional requirement is covered by at least one test case (RTM complete).")
    bullet(doc, "The test summary report is written with a release recommendation.")
    h2(doc, "3.5 Suspension and resumption criteria")
    para(doc, "Testing is suspended if the demo is unreachable for more than 30 minutes or if login does not work "
              "with the published account. Testing resumes when the site is back and a smoke login succeeds.")

    h1(doc, "4. Test environment")
    table(doc, ["Item", "Details"], [
        ["Application URL", P["url"]],
        ["Version", "OrangeHRM OS " + P["version"] + " (public demo, shared data)"],
        ["Operating system", "Windows 11"],
        ["Browser", "Google Chrome 159, window 1400 x 900"],
        ["Account", "Admin / admin123 (published on the login page)"],
        ["Automation stack", "Java 17+ (run with JDK 25), Selenium WebDriver 4.55.0, TestNG 7.12.0, "
                             "Maven 3.10.2 (Maven Wrapper included)"],
        ["Test management", "Word (.docx) and Excel (.xlsx) documents in manual-testing/"],
        ["Evidence", "Screenshots in manual-testing/Bug images/"],
    ], widths=[3.6, 12.4])
    para(doc, "The demo does not allow installing tools on the server and the tests do not need any local server: "
              "ChromeDriver is downloaded automatically by Selenium Manager.", italic=True)

    h1(doc, "5. Test data")
    bullet(doc, "Demo account: Admin / admin123.")
    bullet(doc, "Invalid credentials: Admin / wrong_password, no_such_user_qa / admin123, ' Admin ' / admin123.")
    bullet(doc, "Add User validation: role ESS, status Enabled, passwords QaPass12345! / QaPass12346! / 123.")
    bullet(doc, "PIM: test employee QaAuto Tester<number>; duplicate Employee Id taken from the existing list.")
    bullet(doc, "Recruitment: test candidate QaAuto Cand<number> / qa.auto.<number>@example.com; resume files "
                "qa_resume_<number>.exe and .txt created in the system temp folder.")
    bullet(doc, "Leave: dates 2027-20-12 and 2027-10-12 (format yyyy-dd-mm).")
    para(doc, "The shared demo keeps records created by other users. The tests therefore never depend on a fixed "
              "number of records, except where the demo behaviour is stable (50 rows per employee list page).")

    h1(doc, "6. Roles and responsibilities")
    table(doc, ["Role", "Person", "Responsibility"], [
        ["Test analyst / QA engineer", P["author"], "Requirements review, test design, manual execution, "
                                                     "automation, defect reporting, summary report"],
        ["Developer (external)", "OrangeHRM open source team", "Fixes of reported defects; the demo data is "
                                                               "maintained by OrangeHRM"],
    ], widths=[4.0, 4.2, 7.8])

    h1(doc, "7. Schedule")
    table(doc, ["Activity", "Date", "Output"], [
        ["Requirement analysis, SRS", P["date"], "SRS_OrangeHRM.docx"],
        ["Test design (scenarios, cases, data)", P["date"], "Test_Scenarios, Test_Case.xlsx"],
        ["Manual execution and defect logging", P["date"], "Test_Case.xlsx with results, Bug_Report.xlsx"],
        ["Automation development and full run", P["date"], "src/test/java/orangehrm, surefire reports"],
        ["Traceability, execution report, summary", P["date"], "RTM, Test_Execution, Test_Summary_Report"],
    ], widths=[6.6, 2.8, 6.6])

    h1(doc, "8. Risks and mitigation")
    table(doc, ["Risk", "Impact", "Mitigation"], [
        ["Shared demo data changes during the run (records renamed or deleted by other visitors)",
         "A test that depends on fixed records can fail", "Dynamic test data with a timestamp suffix; assertions "
         "read values from the page instead of hard-coding names; cleanup in finally blocks"],
        ["Demo is slow or temporarily unavailable", "Timeouts, blocked cases", "Explicit waits up to 15 s, page "
         "load timeout 45 s, retry the run"],
        ["SMTP disabled on the demo", "Password reset mail cannot be verified", "Test the reset form and the "
         "result page only; documented as environment limitation (TC-OHRM-011)"],
        ["Admin employee has no leave balance", "Apply Leave shows an empty state", "Verify the empty state "
         "message (TC-OHRM-048) and cover the form through Assign Leave (TC-OHRM-049, TC-OHRM-050)"],
        ["Known defects stay open", "The automated suite ends with failures", "Defect tests are in the TestNG "
         "group 'known-defect' and can be excluded with -DexcludedGroups=known-defect"],
    ], widths=[5.2, 3.8, 7.0])

    h1(doc, "9. Deliverables")
    table(doc, ["Deliverable", "Format", "Location"], [
        ["Software Requirements Specification", "Word", "manual-testing/SRS_OrangeHRM.docx"],
        ["Test Plan", "Word", "manual-testing/Test_Plan_OrangeHRM.docx"],
        ["Test Scenarios", "Word", "manual-testing/Test_Scenarios_OrangeHRM.docx"],
        ["Test Cases with results", "Excel", "manual-testing/Test_Case_OrangeHRM.xlsx"],
        ["Bug Report", "Excel", "manual-testing/Bug_Report_OrangeHRM.xlsx"],
        ["Test Execution report", "Word", "manual-testing/Test_Execution_OrangeHRM.docx"],
        ["Requirement Traceability Matrix", "Word", "manual-testing/RTM_Requirement_Traceability_Matrix_OrangeHRM.docx"],
        ["Test Summary Report", "Word", "manual-testing/Test_Summary_Report_OrangeHRM.docx"],
        ["Automated test suite", "Java / Maven", "src/test/java/orangehrm, pom.xml"],
        ["Defect evidence", "PNG", "manual-testing/Bug images/"],
    ], widths=[5.0, 2.4, 8.6])

    h1(doc, "10. Defect management")
    table(doc, ["Severity", "Definition", "Examples"], [
        ["Critical", "Main flow is blocked or data is lost", "-"],
        ["High", "A main function does not work, or data can be reached without permission",
         "BUG-OHRM-001 (protected data after logout)"],
        ["Medium", "A function works with a limitation or a wrong result in a side case", "-"],
        ["Minor", "Small usability or message problem, workaround exists",
         "BUG-OHRM-002 (dropdown stays open), BUG-OHRM-003 (wrong validation message)"],
    ], widths=[2.2, 6.6, 7.2])
    para(doc, "Priority: High = fix before release; Medium = fix in the next iteration; Low = fix when there is "
              "time. Every defect has an ID (BUG-OHRM-xxx), the test case that found it and a screenshot.")
    doc.save(os.path.join(OUT, "Test_Plan_OrangeHRM.docx"))


# ============================================================================================
# 3. Test Scenarios (Word)
# ============================================================================================
def build_scenarios():
    doc = new_doc(landscape=False)
    title_block(doc, "TEST SCENARIOS", "OrangeHRM OS 5.9.1 - Open Source Demo", meta_pairs(),
                tag="TEST SCENARIOS  |  VERSION 1.0")
    h1(doc, "1. Overview")
    para(doc, "A test scenario is one sentence that says what is tested. Each scenario is linked to the "
              "requirements it covers and to the test cases that execute it. The %d scenarios cover %d "
              "functional requirements with %d test cases." % (T["scenarios"], T["requirements"], T["cases"]))
    h1(doc, "2. Scenarios")
    rows = []
    by_id = {t["id"]: t for t in D.TEST_CASES}
    for sid, mod, name, reqs, cases in D.SCENARIOS:
        passed = sum(1 for c in cases if by_id[c]["status"] == "Pass")
        failed = sum(1 for c in cases if by_id[c]["status"] == "Fail")
        rows.append([sid, mod, name, ", ".join(reqs), ", ".join(cases), "%d / %d" % (passed, len(cases)),
                     "Fail" if failed else "Pass"])
    table(doc, ["ID", "Module", "Scenario", "Requirements", "Test cases", "Passed", "Result"],
          rows, widths=[1.9, 2.2, 4.0, 2.6, 3.2, 1.0, 1.1], font_size=7.5, status_col=6,
          center_cols=[0, 5, 6])
    h1(doc, "3. Notes")
    bullet(doc, "TS-OHRM-005 has one failed case (TC-OHRM-014, BUG-OHRM-001).")
    bullet(doc, "TS-OHRM-008 has one failed case (TC-OHRM-019, BUG-OHRM-002).")
    bullet(doc, "TS-OHRM-011 and TS-OHRM-019 each have one failed case with the same defect (BUG-OHRM-003).")
    doc.save(os.path.join(OUT, "Test_Scenarios_OrangeHRM.docx"))


# ============================================================================================
# 4. Excel: Test Cases
# ============================================================================================
def build_test_case_xlsx():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Test Cases"
    headers = ["Test Case ID", "Module", "Scenario ID", "Test Case Title", "Preconditions", "Step No",
               "Test Step", "Test Data", "Expected Result", "Actual Result", "Status", "Priority", "Tester",
               "Comment", "Bug ID", "Bug Image"]
    widths = [13, 15, 12, 34, 24, 7, 38, 24, 42, 42, 9, 9, 17, 30, 14, 34]
    xl_title(ws, 1, len(headers),
             "Test Cases - OrangeHRM OS 5.9.1  |  %s  |  Prepared by %s  |  %s"
             % (P["cycle"], P["author"], P["date"]))
    xl_header(ws, 2, headers)
    xl_widths(ws, widths)
    ws.freeze_panes = "A3"
    row = 3
    for t in D.TEST_CASES:
        first_row = row
        for i, (step, data, expected) in enumerate(t["steps"]):
            xl_cell(ws, row, 1, t["id"], bold=True)
            xl_cell(ws, row, 2, t["module"])
            xl_cell(ws, row, 3, t["scenario"])
            xl_cell(ws, row, 4, t["title"])
            xl_cell(ws, row, 5, t["precondition"])
            xl_cell(ws, row, 6, i + 1, align="center")
            xl_cell(ws, row, 7, step)
            xl_cell(ws, row, 8, data)
            xl_cell(ws, row, 9, expected)
            xl_cell(ws, row, 10, t["actual"])
            status_bg = GREEN if t["status"] == "Pass" else (RED if t["status"] == "Fail" else AMBER)
            status_color = GREEN_TEXT if t["status"] == "Pass" else (RED_TEXT if t["status"] == "Fail" else AMBER_TEXT)
            xl_cell(ws, row, 11, t["status"], bold=True, bg=status_bg, color=status_color, align="center")
            xl_cell(ws, row, 12, t["priority"], align="center")
            xl_cell(ws, row, 13, P["author"])
            xl_cell(ws, row, 14, t["comment"] or "")
            bug = xl_cell(ws, row, 15, t["bug"] or "")
            if t["bug"]:
                bug.font = Font(bold=True, size=9.5, color=RED_TEXT)
            xl_cell(ws, row, 16, t["image"] or "")
            row += 1
    ws.auto_filter.ref = "A2:P%d" % (row - 1)

    # Summary sheet
    s = wb.create_sheet("Summary")
    xl_widths(s, [26, 10, 10, 10, 10, 12, 12])
    xl_title(s, 1, 7, "Execution summary by module  |  %s  |  %s" % (P["cycle"], P["date"]))
    xl_header(s, 3, ["Module", "Cases", "Passed", "Failed", "Blocked", "Pass rate", "Automated"])
    r = 4
    for m in D.module_summary():
        xl_cell(s, r, 1, m["module"], bold=True)
        xl_cell(s, r, 2, m["cases"], align="center")
        xl_cell(s, r, 3, m["passed"], align="center", bg=GREEN if m["passed"] else None,
                color=GREEN_TEXT if m["passed"] else None)
        xl_cell(s, r, 4, m["failed"], align="center", bg=RED if m["failed"] else None,
                color=RED_TEXT if m["failed"] else None)
        xl_cell(s, r, 5, m["blocked"], align="center")
        xl_cell(s, r, 6, "%.1f %%" % m["pass_rate"], align="center")
        xl_cell(s, r, 7, m["automated"], align="center")
        r += 1
    xl_cell(s, r, 1, "TOTAL", bold=True, bg=LIGHT)
    for col, value in ((2, T["cases"]), (3, T["passed"]), (4, T["failed"]), (5, T["blocked"]),
                       (6, "%.1f %%" % T["pass_rate"]), (7, T["automated"])):
        xl_cell(s, r, col, value, bold=True, bg=LIGHT, align="center")
    r += 2
    s.cell(row=r, column=1, value="Status legend").font = Font(bold=True, size=11)
    r += 1
    xl_cell(s, r, 1, "Pass", bg=GREEN, color=GREEN_TEXT, bold=True, align="center")
    xl_cell(s, r, 2, "The actual result matches the expected result")
    r += 1
    xl_cell(s, r, 1, "Fail", bg=RED, color=RED_TEXT, bold=True, align="center")
    xl_cell(s, r, 2, "The actual result does not match the expected result; a defect ID is given")
    r += 1
    xl_cell(s, r, 1, "Blocked", bg=AMBER, color=AMBER_TEXT, bold=True, align="center")
    xl_cell(s, r, 2, "The case could not be executed")
    r += 2
    xl_cell(s, r, 1, "Failed cases")
    r += 1
    for t in D.TEST_CASES:
        if t["status"] == "Fail":
            xl_cell(s, r, 1, t["id"], bold=True)
            xl_cell(s, r, 2, t["bug"], color=RED_TEXT, bold=True)
            s.merge_cells(start_row=r, start_column=3, end_row=r, end_column=7)
            xl_cell(s, r, 3, t["title"] + " - " + (t["comment"] or ""))
            r += 1
    wb.save(os.path.join(OUT, "Test_Case_OrangeHRM.xlsx"))


# ============================================================================================
# 5. Excel: Bug Report
# ============================================================================================
def build_bug_report_xlsx():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Bug Report"
    headers = ["Bug ID", "Title", "Module", "Test Case ID", "Severity", "Priority", "Environment",
               "Steps To Reproduce", "Expected Result", "Actual Result", "Status", "Reported By", "Date",
               "Attachment", "Notes"]
    widths = [15, 36, 16, 20, 10, 10, 28, 44, 36, 44, 9, 17, 11, 40, 40]
    xl_title(ws, 1, len(headers),
             "Bug Report - OrangeHRM OS 5.9.1  |  %s  |  Reported by %s  |  %s"
             % (P["cycle"], P["author"], P["date"]))
    xl_header(ws, 2, headers)
    xl_widths(ws, widths)
    ws.freeze_panes = "A3"
    row = 3
    for b in D.BUGS:
        sev_bg = RED if b["severity"] in ("High", "Critical") else (AMBER if b["severity"] == "Medium" else GREEN)
        sev_color = RED_TEXT if b["severity"] in ("High", "Critical") else (AMBER_TEXT if b["severity"] == "Medium"
                                                                            else GREEN_TEXT)
        values = [b["id"], b["title"], b["module"], b["test_case"], b["severity"], b["priority"],
                  b["environment"], b["steps"], b["expected"], b["actual"], b["status"], b["reported_by"],
                  b["date"], b["attachment"], b["notes"]]
        for i, v in enumerate(values, start=1):
            c = xl_cell(ws, row, i, v)
            if i == 1:
                c.font = Font(bold=True, size=9.5)
            if i == 5:
                c.fill = PatternFill("solid", fgColor=sev_bg)
                c.font = Font(bold=True, size=9.5, color=sev_color)
                c.alignment = Alignment(horizontal="center", vertical="top")
            if i == 11:
                c.fill = PatternFill("solid", fgColor=AMBER)
                c.font = Font(bold=True, size=9.5, color=AMBER_TEXT)
                c.alignment = Alignment(horizontal="center", vertical="top")
        ws.row_dimensions[row].height = 120
        row += 1
    ws.auto_filter.ref = "A2:O%d" % (row - 1)

    s = wb.create_sheet("Summary")
    xl_widths(s, [30, 12, 12])
    xl_title(s, 1, 3, "Defect summary  |  %s" % P["date"])
    xl_header(s, 3, ["Metric", "Count", "Details"])
    r = 4
    sev = {}
    for b in D.BUGS:
        sev[b["severity"]] = sev.get(b["severity"], 0) + 1
    rows = [
        ("Total defects", len(D.BUGS), "BUG-OHRM-001 to BUG-OHRM-003"),
        ("Open", len([b for b in D.BUGS if b["status"] == "Open"]), "All defects are open"),
        ("Closed / retested", 0, "-"),
        ("High severity", sev.get("High", 0), "Session / security (BUG-OHRM-001)"),
        ("Medium severity", sev.get("Medium", 0), "-"),
        ("Minor severity", sev.get("Minor", 0), "Usability and validation message (BUG-OHRM-002, BUG-OHRM-003)"),
        ("Found by manual testing", len(D.BUGS), "Exploratory session and test cases"),
        ("Covered by automated test", len(D.BUGS), "Each defect has a known-defect TestNG test"),
    ]
    for name, count, details in rows:
        xl_cell(s, r, 1, name, bold=True)
        xl_cell(s, r, 2, count, align="center")
        xl_cell(s, r, 3, details)
        r += 1
    r += 1
    xl_header(s, r, ["Severity", "Count", "Defect IDs"])
    r += 1
    for level in ("High", "Medium", "Minor"):
        xl_cell(s, r, 1, level, bold=True)
        xl_cell(s, r, 2, sev.get(level, 0), align="center")
        xl_cell(s, r, 3, ", ".join(b["id"] for b in D.BUGS if b["severity"] == level) or "-")
        r += 1
    r += 1
    xl_cell(s, r, 1, "Screenshots are stored in manual-testing/Bug images/")
    wb.save(os.path.join(OUT, "Bug_Report_OrangeHRM.xlsx"))


# ============================================================================================
# 6. Test Execution (Word)
# ============================================================================================
def build_execution(run_info):
    doc = new_doc()
    title_block(doc, "TEST EXECUTION REPORT", "OrangeHRM OS 5.9.1 - Open Source Demo", meta_pairs(),
                tag="TEST EXECUTION  |  CYCLE 1")
    h1(doc, "1. Execution summary")
    auto_text = ("%d passed and %d failed (the four known-defect tests, one per failed manual case)"
                 % (run_info["automated_passed"], run_info["automated_failed"]))
    if run_info["automated_skipped"]:
        auto_text += " and %d skipped (%s)" % (run_info["automated_skipped"], run_info["skip_note"])
    para(doc, "Cycle 1 executed all %d manual test cases: %d passed, %d failed and %d blocked. Pass rate: %.1f %%. "
              "Each failed case is linked to an open defect. The automated suite executed %d tests: %s."
         % (T["cases"], T["passed"], T["failed"], T["blocked"], T["pass_rate"], T["automated"], auto_text))
    rows = []
    for m in D.module_summary():
        rows.append([m["module"], m["cases"], m["passed"], m["failed"], m["blocked"],
                     "%.1f %%" % m["pass_rate"], m["automated"]])
    rows.append(["TOTAL", T["cases"], T["passed"], T["failed"], T["blocked"], "%.1f %%" % T["pass_rate"],
                 T["automated"]])
    table(doc, ["Module", "Cases", "Passed", "Failed", "Blocked", "Pass rate", "Automated"],
          rows, widths=[4.2, 1.6, 1.7, 1.6, 1.8, 2.4, 2.2], center_cols=[1, 2, 3, 4, 5, 6])

    h1(doc, "2. Failed test cases")
    table(doc, ["Test case", "Title", "Bug ID", "Severity", "Comment"], [
        ["TC-OHRM-014", "Browser Back button must not show protected data after logout", "BUG-OHRM-001", "High",
         "Cached PIM employee list with 50 rows is shown after logout + Back"],
        ["TC-OHRM-019", "User dropdown closes when the profile icon is clicked again", "BUG-OHRM-002", "Minor",
         "Dropdown stays open until the user clicks outside"],
        ["TC-OHRM-029", "Confirm Password shows Required on an empty Add User form", "BUG-OHRM-003", "Minor",
         "Shows 'Passwords do not match' on an empty form"],
        ["TC-OHRM-066", "Confirm Password shows Required on an empty Update Password form", "BUG-OHRM-003", "Minor",
         "Same defect as TC-OHRM-029 on a second form"],
    ], widths=[2.2, 5.6, 2.4, 1.6, 5.2], font_size=8.5, center_cols=[0, 2, 3])

    h1(doc, "3. Notes on the environment and the demo data")
    bullet(doc, "Forgot your password? (TC-OHRM-011): the reset form works, but the demo has SMTP disabled and "
                "shows 'Reset password link was not sent'. The case is a pass for the form flow and the "
                "limitation is documented.")
    bullet(doc, "Apply Leave (TC-OHRM-048): the Admin employee had no leave entitlement during the manual cycle, "
                "so the empty state message 'No Leave Types with Leave Balance' was the result. The shared demo "
                "later showed the Apply Leave form with the balance. The automated test accepts both states: the "
                "message when there is no balance, or the form with Leave Type, Leave Balance in Day(s), From "
                "Date and To Date when a balance exists. Assign Leave covers the leave type list and the balance "
                "display.")
    bullet(doc, "The public demo is shared and it was reset during this cycle. The employee list first showed "
                "99 to 115 records from other visitors (and the Admin display name changed) and later reset to "
                "the clean seed: 4 employees, 1 system user, 0 vacancies. Tests read names, counts and records "
                "from the page at run time, so they do not depend on those records.")
    bullet(doc, "TC-OHRM-026 filters by the Admin role and TC-OHRM-036 (paging) applies only to a list with more "
                "than one page: it passed on the 115-record state, and its automated test skips itself when the "
                "reset demo shows a single page.")
    bullet(doc, "Records created during testing (employee QaAuto Tester, candidate QaAuto Cand) were deleted "
                "after the check; the Work Email changed during an exploratory probe was restored to its "
                "original value.")

    h1(doc, "4. Test execution details")
    table(doc, ["Item", "Value"], [
        ["Manual cycle date", P["date"]],
        ["Manual cases executed", T["cases"]],
        ["Manual pass / fail / blocked", "%d / %d / %d" % (T["passed"], T["failed"], T["blocked"])],
        ["Automated tests executed", run_info["automated_total"]],
        ["Automated pass / fail / skipped", "%d / %d / %d" % (run_info["automated_passed"],
                                                             run_info["automated_failed"],
                                                             run_info["automated_skipped"])],
        ["Automated suite duration", run_info["duration"]],
        ["Automated command", "mvnw test (headless Chrome, live demo)"],
        ["Reports", "target/surefire-reports/index.html and target/surefire-reports/*.txt"],
    ], widths=[5.0, 11.0])
    doc.save(os.path.join(OUT, "Test_Execution_OrangeHRM.docx"))


# ============================================================================================
# 7. RTM (Word, landscape)
# ============================================================================================
def build_rtm():
    doc = new_doc(landscape=True)
    title_block(doc, "REQUIREMENT TRACEABILITY MATRIX", "OrangeHRM OS 5.9.1 - Open Source Demo", meta_pairs(),
                tag="RTM  |  VERSION 1.0")
    h1(doc, "1. Overview")
    para(doc, "The matrix links every functional requirement to the scenario, the manual test case, the automated "
              "test and the result. Coverage: %d of %d functional requirements (100 %%). %d requirements have an "
              "open defect in one clause (FR-SES-03, FR-NAV-04, FR-ADM-08, FR-MYI-05)."
         % (T["requirements"], T["requirements"], 4))

    sc_of = {}
    for sid, mod, name, reqs, cases in D.SCENARIOS:
        for rid in reqs:
            sc_of.setdefault(rid, []).append(sid)
    by_id = {t["id"]: t for t in D.TEST_CASES}

    h1(doc, "2. Functional requirements")
    rows = []
    for rid, mod, text, prio in D.REQUIREMENTS:
        cases = [t["id"] for t in D.TEST_CASES if t["scenario"] in sc_of.get(rid, [])]
        related = []
        for sid in sc_of.get(rid, []):
            for c in cases:
                if by_id[c]["scenario"] == sid and c not in related:
                    related.append(c)
        failed = [c for c in related if by_id[c]["status"] == "Fail"]
        automated = [by_id[c]["automated"] for c in related if by_id[c]["automated"]]
        short = text if len(text) <= 110 else text[:107] + "..."
        rows.append([rid, short, ", ".join(sc_of.get(rid, [])), ", ".join(related),
                     ", ".join(a.split("#")[0] + "#" + a.split("#")[1].split("_")[0] for a in automated[:2])
                     + (" +%d" % (len(automated) - 2) if len(automated) > 2 else ""),
                     "Fail (" + ", ".join(sorted(set(by_id[c]["bug"] for c in failed))) + ")" if failed else "Pass"])
    table(doc, ["FR ID", "Requirement (short)", "Scenario", "Test cases", "Automated test(s)", "Result"],
          rows, widths=[1.8, 8.0, 2.0, 4.6, 6.4, 2.8], font_size=7, status_col=5, center_cols=[0, 2, 5])

    h1(doc, "3. Non-functional requirements")
    nfr_map = {
        "NFR-01": "TC-OHRM-028, TC-OHRM-030 to TC-OHRM-034, TC-OHRM-062",
        "NFR-02": "Observed in every page load (manual + automated run)",
        "NFR-03": "TC-OHRM-010, TC-OHRM-012, TC-OHRM-013, TC-OHRM-014 (Fail - BUG-OHRM-001)",
        "NFR-04": "Manual and automated execution in Chrome 159 at 1400 x 900",
        "NFR-05": "Negative cases in Login, Admin, PIM, Leave, Recruitment, My Info",
        "NFR-06": "TC-OHRM-001",
        "NFR-07": "TC-OHRM-011 (environment limitation, documented)",
    }
    table(doc, ["NFR ID", "Category", "Requirement (short)", "How it is verified"],
          [[n[0], n[1], n[2] if len(n[2]) <= 120 else n[2][:117] + "...", nfr_map[n[0]]] for n in D.NON_FUNCTIONAL],
          widths=[1.6, 2.2, 11.4, 10.4], font_size=7.5, center_cols=[0])

    h1(doc, "4. Defect to requirement mapping")
    table(doc, ["Defect", "Severity", "Test case", "Requirement", "Status"], [
        ["BUG-OHRM-001", "High", "TC-OHRM-014", "FR-SES-03", "Open"],
        ["BUG-OHRM-002", "Minor", "TC-OHRM-019", "FR-NAV-04", "Open"],
        ["BUG-OHRM-003", "Minor", "TC-OHRM-029, TC-OHRM-066", "FR-ADM-08, FR-MYI-05", "Open"],
    ], widths=[2.6, 1.8, 4.0, 4.2, 1.8], center_cols=[1, 4])

    h1(doc, "5. Automation mapping")
    para(doc, "Every manual test case has one automated test method with the same number in its name, for example "
              "TC-OHRM-042 -> PimTests#tc042_duplicateEmployeeIdRejected. Tests in the TestNG group 'known-defect' "
              "are written to fail while their defect is open: tc014 (BUG-OHRM-001), tc019 (BUG-OHRM-002), tc029 "
              "and tc066 (BUG-OHRM-003).")
    doc.save(os.path.join(OUT, "RTM_Requirement_Traceability_Matrix_OrangeHRM.docx"))


# ============================================================================================
# 8. Test Summary Report (Word)
# ============================================================================================
def build_summary(run_info):
    doc = new_doc()
    title_block(doc, "TEST SUMMARY REPORT", "OrangeHRM OS 5.9.1 - Open Source Demo", meta_pairs(),
                tag="TEST SUMMARY  |  CYCLE 1")
    h1(doc, "1. Executive summary")
    para(doc, "Cycle 1 tested the OrangeHRM OS 5.9.1 public demo with %d manual test cases and %d automated tests. "
              "%d manual cases passed and %d failed (pass rate %.1f %%). Testing found %d open defects: one High "
              "severity security issue and two Minor issues. All %d functional requirements are covered by at "
              "least one test case."
         % (T["cases"], T["automated"], T["passed"], T["failed"], T["pass_rate"], T["defects"],
            T["requirements"]))
    para(doc, "Recommendation: the application is not ready for release until BUG-OHRM-001 is fixed. The two Minor "
              "defects have a workaround and can be accepted for a release with known issues.", bold=True)

    h1(doc, "2. Test objective and scope")
    para(doc, "Objective: verify that the main HR flows (login, session handling, navigation, user management, "
              "employees, leave, timesheets, recruitment and personal data) work as specified, that invalid input "
              "is rejected with a clear message, and that no protected data is reachable without a session.")
    para(doc, "Scope: Login and Session, Dashboard and Navigation, Admin (User Management), PIM (Employees), "
              "Leave, Time, Recruitment, My Info, and a smoke check of Directory, Performance, Claim, Buzz and "
              "Maintenance. Out of scope: load and performance testing, penetration testing, mobile and "
              "cross-browser testing, ESS role, e-mail delivery.")

    h1(doc, "3. Test execution summary")
    rows = []
    for m in D.module_summary():
        rows.append([m["module"], m["cases"], m["passed"], m["failed"], m["blocked"],
                     "%.1f %%" % m["pass_rate"], m["automated"]])
    rows.append(["TOTAL", T["cases"], T["passed"], T["failed"], T["blocked"], "%.1f %%" % T["pass_rate"],
                 T["automated"]])
    table(doc, ["Module", "Cases", "Passed", "Failed", "Blocked", "Pass rate", "Automated"],
          rows, widths=[4.2, 1.6, 1.7, 1.6, 1.8, 2.4, 2.2], center_cols=[1, 2, 3, 4, 5, 6])
    auto_summary = ("Automated suite: %d tests executed, %d passed, %d failed (the known-defect tests)"
                    % (run_info["automated_total"], run_info["automated_passed"], run_info["automated_failed"]))
    if run_info["automated_skipped"]:
        auto_summary += ", %d skipped (%s)" % (run_info["automated_skipped"], run_info["skip_note"])
    para(doc, auto_summary + ", duration %s. All four failures are expected and match the four failed manual "
                             "cases." % run_info["duration"], italic=True)

    h1(doc, "4. Defect summary")
    table(doc, ["Bug ID", "Title", "Module", "Severity", "Priority", "Status", "Test case"],
          [[b["id"], b["title"], b["module"], b["severity"], b["priority"], b["status"], b["test_case"]]
           for b in D.BUGS], widths=[2.4, 5.4, 2.4, 1.4, 1.4, 1.3, 1.7], font_size=8, center_cols=[3, 4, 5])
    for b in D.BUGS:
        h2(doc, "%s - %s" % (b["id"], b["title"]))
        table(doc, ["Field", "Details"], [
            ["Severity / Priority", "%s / %s" % (b["severity"], b["priority"])],
            ["Module / Test case", "%s / %s" % (b["module"], b["test_case"])],
            ["Steps to reproduce", b["steps"]],
            ["Expected result", b["expected"]],
            ["Actual result", b["actual"]],
            ["Evidence", "manual-testing/Bug images/" + b["attachment"]],
            ["Notes", b["notes"]],
        ], widths=[3.4, 12.6], zebra=False, font_size=8.5)

    h1(doc, "5. Requirement coverage")
    table(doc, ["Metric", "Value"], [
        ["Functional requirements", T["requirements"]],
        ["Covered by at least one test case", "%d (100 %%)" % T["requirements"]],
        ["Fully passing", "%d" % (T["requirements"] - 4)],
        ["With an open defect in one clause", "4 (FR-SES-03, FR-NAV-04, FR-ADM-08, FR-MYI-05)"],
        ["Non-functional requirements", T["nfr"]],
        ["Scenarios", T["scenarios"]],
    ], widths=[7.0, 9.0])
    para(doc, "Details per requirement are in RTM_Requirement_Traceability_Matrix_OrangeHRM.docx.")

    h1(doc, "6. Test metrics")
    table(doc, ["Metric", "Value"], [
        ["Manual test cases", T["cases"]],
        ["Passed / Failed / Blocked", "%d / %d / %d" % (T["passed"], T["failed"], T["blocked"])],
        ["Pass rate", "%.1f %%" % T["pass_rate"]],
        ["Automated tests", T["automated"]],
        ["Automated pass / fail / skipped", "%d / %d / %d" % (run_info["automated_passed"],
                                                             run_info["automated_failed"],
                                                             run_info["automated_skipped"])],
        ["Defects found", T["defects"]],
        ["Defects per severity (High / Medium / Minor)", "1 / 0 / 2"],
        ["Defects open / closed", "%d / 0" % T["defects"]],
        ["Defect detection rate by automation", "3 of 3 defects have a known-defect automated test"],
    ], widths=[6.5, 9.5])

    h1(doc, "7. Automation summary")
    bullet(doc, "Stack: Java 17+, Selenium WebDriver 4.55.0, TestNG 7.12.0, Maven 3.10.2 with the Maven Wrapper.")
    bullet(doc, "Pattern: Page Object Model - pages/ hold locators and actions, data/ holds the account, "
                "tests/ hold only the steps and the checks.")
    bullet(doc, "Run: mvnw test (headless Chrome against the live demo). Single class: mvnw test -Dtest=PimTests.")
    bullet(doc, "Known defects: mvnw test -DexcludedGroups=known-defect runs the suite without the four "
                "defect tests and ends with BUILD SUCCESS.")
    bullet(doc, "Cleanup: created employees and candidates are deleted in finally blocks, so the shared demo "
                "data stays clean even when a test fails.")

    h1(doc, "8. Observations and lessons learned")
    bullet(doc, "The public demo is a shared sandbox and it was reset during the cycle (115 records with other "
                "visitors' data, then the clean seed with 4 employees and no vacancy). Tests that hard-code demo "
                "records are fragile; dynamic test data and conditional checks are the right approach.")
    bullet(doc, "The server session is ended correctly on logout; the leak found in BUG-OHRM-001 comes from the "
                "browser cache. Cache headers and a session check on page restore are the suggested fix.")
    bullet(doc, "The API accepted an invalid Work Email only when I typed it into a field whose model was not "
                "updated; with the correct value the format validation worked. The first finding was a test "
                "artefact and was not reported.")
    bullet(doc, "Server-side validation cannot be checked through the UI for some fields (the forms validate "
                "first); API-level negative tests are a good next step.")
    bullet(doc, "Duplicate employee ids, weak passwords, empty and whitespace-only names, invalid dates, invalid "
                "e-mail formats and a disallowed .exe resume are all rejected with clear messages.")

    h1(doc, "9. Release recommendation")
    table(doc, ["Defect", "Severity", "Recommendation"], [
        ["BUG-OHRM-001", "High", "Fix before release: set Cache-Control: no-store on authenticated pages and "
                                 "re-validate the session when the page is restored from history"],
        ["BUG-OHRM-002", "Minor", "Accept with known issue or fix in the next iteration (workaround: click "
                                  "outside of the menu)"],
        ["BUG-OHRM-003", "Minor", "Fix in the next iteration: show 'Required' before the match rule for Confirm "
                                  "Password"],
    ], widths=[2.6, 1.8, 11.6], center_cols=[1])
    para(doc, "Cycle result: PASS WITH OPEN DEFECTS. Release decision: HOLD until BUG-OHRM-001 is fixed and "
              "retested.", bold=True)

    h1(doc, "10. Sign-off")
    table(doc, ["Role", "Name", "Date", "Signature"], [
        ["QA engineer", P["author"], P["date"], ""],
        ["Project owner / reviewer", "", "", ""],
    ], widths=[4.0, 4.5, 2.5, 5.0])
    doc.save(os.path.join(OUT, "Test_Summary_Report_OrangeHRM.docx"))


def main():
    run_info = {
        "automated_total": int(os.environ.get("OHRM_AUTO_TOTAL", "75")),
        "automated_passed": int(os.environ.get("OHRM_AUTO_PASSED", "70")),
        "automated_failed": int(os.environ.get("OHRM_AUTO_FAILED", "4")),
        "automated_skipped": int(os.environ.get("OHRM_AUTO_SKIPPED", "1")),
        "skip_note": os.environ.get("OHRM_SKIP_NOTE", "TC-OHRM-036 (paging) is skipped because the reset demo "
                                                     "data has a single page of employees"),
        "duration": os.environ.get("OHRM_RUN_DURATION", "about 17 minutes"),
    }
    build_srs()
    build_test_plan()
    build_scenarios()
    build_test_case_xlsx()
    build_bug_report_xlsx()
    build_execution(run_info)
    build_rtm()
    build_summary(run_info)
    print("Generated documents in", OUT)
    for name in sorted(os.listdir(OUT)):
        print("  ", name)


if __name__ == "__main__":
    main()
