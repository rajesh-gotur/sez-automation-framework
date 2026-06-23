# SEZ Automation Framework

## Overview

SEZ Automation Framework is a Python-based Selenium automation framework developed to automate workflows within the SEZ Online Portal.

The framework performs:

* Automated Login
* CAPTCHA Processing
* Excel Report Downloads
* Search Request Processing
* BOE PDF Generation
* Automated PDF Storage
* Logging and Reporting

The framework follows the Page Object Model (POM) design pattern and is designed for maintainability, scalability, and reusability.

---

# Technology Stack

| Component        | Technology                     |
| ---------------- | ------------------------------ |
| Language         | Python                         |
| Automation       | Selenium WebDriver             |
| OCR Engine       | EasyOCR                        |
| Image Processing | OpenCV                         |
| Test Runner      | Pytest                         |
| Logging          | Colorlog                       |
| Browser          | Google Chrome                  |
| PDF Generation   | Chrome DevTools Protocol (CDP) |

---

# Framework Architecture

```text
Tests
   ↓
Page Objects
   ↓
Base Page
   ↓
Selenium Driver
   ↓
SEZ Online Portal
```

---

# Project Structure

```text
SEZ-Automation
│
├── config
│   └── config.json
│
├── pages
│   ├── base_page.py
│   ├── login_page.py
│   └── dashboard_page.py
│
├── tests
│   ├── test_login.py
│   └── test_print_boe.py
│
├── utils
│   ├── logger.py
│   └── ocr_engine.py
│
├── screenshots
├── logs
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Environment Setup

## Create Virtual Environment

```bash
python -m venv myvenv
```

Activate:

```bash
myvenv\Scripts\activate
```

Install Packages:

```bash
pip install -r requirements.txt
```

---

# Configuration

Project configuration is stored inside:

```text
config/config.json
```

Example:

```json
{
  "url": "https://sezonline-ndml.co.in/",
  "username": "USERNAME",
  "password": "PASSWORD",
  "headless": false,
  "from_date": "01/06/2026",
  "to_date": "18/06/2026",
  "request_id": "172600786632",
  "pdf_path": "C:\\Downloads"
}
```

---

# CAPTCHA Handling Workflow

The SEZ Portal uses image-based CAPTCHA.

Workflow:

1. CAPTCHA image captured using Selenium screenshot.
2. Screenshot saved locally.
3. OpenCV converts image to grayscale.
4. Image enlarged for OCR accuracy.
5. EasyOCR extracts text.
6. Extracted text entered automatically into CAPTCHA textbox.
7. Login submitted.

Flow:

```text
CAPTCHA Image
      ↓
Screenshot
      ↓
OpenCV Processing
      ↓
EasyOCR
      ↓
Extracted Text
      ↓
Login
```

---

# Excel Download Workflow

```text
Login
   ↓
Reports
   ↓
Trade Data
   ↓
Select Module
   ↓
Enter Dates
   ↓
Export
   ↓
Excel Downloaded
```

Supported Modules:

* BILL OF ENTRY
* DTA SALE

---

# BOE PDF Workflow

```text
Login
   ↓
Search Request
   ↓
Enter Request ID
   ↓
Search
   ↓
Open Request
   ↓
View Print
   ↓
Select Original Copy
   ↓
OK
   ↓
New Tab Opens
   ↓
Generate PDF
   ↓
Store PDF
```

---

# Alert Handling

The application occasionally displays:

```text
You have logged out some other user's session.
```

The framework automatically:

* Detects alert
* Reads alert text
* Accepts alert
* Continues execution

---

# Popup Handling

A DriverJS tour popup appears after login.

Framework removes:

```text
.driver-overlay
.driver-popover
```

using JavaScript execution.

---

# iFrame Handling

BOE Print window opens inside an iframe.

Framework:

```python
switch_to_frame()
```

used before interacting with:

* Original Checkbox
* OK Button

After completion:

```python
switch_to_default_content()
```

---

# Multi Tab Handling

BOE Print opens a new browser tab.

Framework:

```python
switch_to_last_tab()
```

Switches automatically.

After PDF generation:

```python
driver.close()
```

Returns to original window.

---

# PDF Generation

PDF generation does not use Ctrl + P.

Chrome DevTools Protocol is used:

```python
Page.printToPDF
```

Benefits:

* Faster
* Stable
* No OS interaction
* Headless compatible

Generated PDF:

```text
RequestID.pdf
```

Example:

```text
172600786632.pdf
```

---

# Logging Framework

Features:

* Timestamped Logs
* INFO Logs
* WARNING Logs
* ERROR Logs
* Colored Console Logs
* File Logging

Example:

```text
2026-06-23 17:10:00 | INFO | Login Successful
```

---

# Execute Tests

Run all tests:

```bash
pytest -v -s
```

Run Login Workflow:

```bash
pytest tests/test_login.py -v -s
```

Run BOE Workflow:

```bash
pytest tests/test_print_boe.py -v -s
```

---

# Future Enhancements

* Allure Reporting
* Jenkins CI/CD
* Docker Support
* Parallel Execution
* Retry Mechanism
* Email Reporting
* Screenshot on Failure
* GitHub Actions

```
```
## Key Automation Challenges Solved

This framework addresses several real-world web automation challenges:

* CAPTCHA-based authentication using OCR.
* Dynamic DriverJS onboarding popups.
* JavaScript overlays blocking Selenium clicks.
* Unexpected browser alerts during login.
* Read-only and non-interactable fields in headless execution.
* Dynamic request-based search workflows.
* iFrame-based print dialogs.
* Multi-tab browser handling.
* Automated PDF generation using Chrome DevTools Protocol (CDP).
* Headless browser execution support.
* Structured logging with timestamps and severity levels.

These solutions make the framework robust for enterprise-style web automation scenarios.

