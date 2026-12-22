# Lab 14: Python Selenium I — Automating a Web Application Through Selenium Grid

## Overview

This lab demonstrates browser automation using Python, Selenium WebDriver, Selenium Grid, and pytest. The OpsInventory Flask application is tested through a remote Chrome browser running in Docker.

The work covers WebDriver sessions, locator strategies, form interactions, synchronization, browser contexts, and the Page Object Model.

## Technologies

- Python 3.12.3
- Selenium 4.21.0
- pytest 8.2.2
- Flask
- Docker Engine and Docker Compose
- Selenium Grid 4.21.0
- Chrome
- Requests

## Project Structure

```text
Lab_14_Python_Selenium_I_Automating_Web_Application_Through_Selenium_Grid/
├── app/
│   └── app.py
├── scripts/
│   ├── lab_config.py
│   ├── first_session.py
│   ├── inventory_report.py
│   ├── add_item.py
│   ├── reports_naive.py
│   ├── reports_wait.py
│   ├── advanced.py
│   └── shots/
├── framework/
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── login_page.py
│   │   ├── inventory_page.py
│   │   ├── add_item_page.py
│   │   └── reports_page.py
│   ├── tests/
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   ├── test_add_item.py
│   │   └── test_reports.py
│   ├── conftest.py
│   └── pytest.ini
├── evidence/
│   ├── task-1-deployment.txt
│   ├── task-2-webdriver-session.txt
│   ├── task-3-locator-report.txt
│   ├── task-4-form-interaction.txt
│   ├── task-5-explicit-waits.txt
│   ├── task-6-advanced-browser-contexts.txt
│   └── task-7-pom-pytest.txt
├── docker-compose.yml
└── README.md
```

## Tasks Completed

### Task 1 — Application and Selenium Grid Deployment

- Deployed the Flask OpsInventory application and Selenium Chrome Grid using Docker Compose.
- Verified Grid readiness and application health.
- Confirmed that the browser container can communicate with the application.

### Task 2 — WebDriver Protocol and First Session

- Created a remote WebDriver session.
- Navigated to the login page and inspected page elements.
- Captured a browser screenshot for local verification.
- Closed the WebDriver session correctly.

### Task 3 — Locator Strategies and Table Extraction

- Practised ID, CSS selector, XPath, tag name, link text, partial link text, and name locators.
- Extracted inventory table rows and attributes.
- Identified critical inventory items and calculated the total quantity.

### Task 4 — Form Interaction

- Entered text and quantity values.
- Selected a category using Selenium Select.
- Set the critical checkbox state.
- Submitted a valid inventory item and verified its result.
- Tested validation for missing required fields.

### Task 5 — Synchronization and Explicit Waits

- Demonstrated a timing failure using an immediate element lookup.
- Compared implicit and explicit waits.
- Used expected conditions for report readiness, row presence, button clickability, and JavaScript alerts.
- Verified the generated report totals.

### Task 6 — Advanced Browser Contexts

- Accepted and dismissed JavaScript confirmation alerts.
- Detected stale elements after DOM replacement.
- Executed JavaScript through WebDriver.
- Switched into and out of an iframe.
- Opened, switched between, and closed browser windows.
- Inspected and deleted session cookies.

### Task 7 — Page Object Model and pytest

- Created reusable page objects for login, inventory, adding items, and reports.
- Implemented pytest fixtures for driver setup, data reset, and logged-in state.
- Configured smoke tests and screenshot-on-failure handling.
- Separated page locators and actions from test assertions.
- Executed the complete automated test suite.

## Test Results

| Verification | Result |
|---|---:|
| Full pytest suite | 11 passed |
| Smoke tests | 2 passed |
| Remaining smoke tests | 9 deselected |
| Raw `find_element` calls in tests | 0 |
| Remaining Selenium Grid sessions | 0 |
| Python syntax checks | Passed |

## Running the Tests

Activate the lab virtual environment:

```bash
source .venv/bin/activate
```

Run the full test suite:

```bash
cd framework
pytest -v --junitxml=artifacts/junit.xml
```

Run smoke tests:

```bash
pytest -m smoke -q
```

## Evidence

The `evidence/` directory contains task-wise text records documenting deployment, WebDriver sessions, locator checks, form interactions, explicit waits, browser contexts, and pytest results.

## Key Learnings

- Remote WebDriver communication through Selenium Grid.
- Reliable locator strategies and web-element interaction.
- Handling dynamically loaded content with explicit waits.
- Managing alerts, stale elements, frames, windows, and cookies.
- Building reusable Page Object Model classes.
- Automating functional tests with pytest fixtures and markers.
- Releasing browser sessions reliably to prevent Grid resource leaks.

## Conclusion

Successfully completed the seven core tasks of the Selenium automation lab. The application was tested using remote Chrome sessions, and the pytest Page Object Model suite completed with **11 passing tests**.
