# E-Commerce QA Automation Suite

A robust automation testing framework built using **Python**, **Pytest**, and **Playwright** to validate the core functionalities and visual layouts of an e-commerce platform. The project includes a self-contained **Flask mock server** to facilitate end-to-end (E2E) UI validation, API authentication bypass, and visual regression testing in isolation.

---

## 🚀 Features

* **Parallel Test Execution:** Utilizes `pytest-xdist` to run multiple test cases concurrently across parallel workers, drastically reducing execution time.
* **Cross-Browser Testing:** Configured to run seamless browser automation via Playwright's Chromium engine.
* **Visual Regression Testing:** Captures layout snapshots and validates UI elements against a baseline reference while masking dynamic content like promotional banners.
* **Mock Backend Server:** Includes an embedded Flask development server mimicking real production endpoints (`/`, `/cart`, `/checkout`, and API Auth) so the testing suite runs fully decoupled from live external environments.
* **Allure Test Reporting:** Generates comprehensive, visual test execution logs and reports.

---

## 🛠️ Project Structure

```text
ecommerce-qa-suite/
│
├── config/                  # Automation configuration and saved browser states
│   └── auth_state.json      # Bypassed browser storage states
│
├── tests/                   # Test Suite Folder
│   ├── conftest.py          # Fixtures for Playwright, Auth State, and browser contexts
│   ├── test_search_cart.py  # Visual validation & layout tests
│   └── test_checkout_errors.py # Edge cases and form input validation tests
│
├── app.py                   # Mock E-Commerce Backend (Flask Server)
├── pytest.ini               # Pytest global settings and CLI configurations
└── README.md                # Project documentation