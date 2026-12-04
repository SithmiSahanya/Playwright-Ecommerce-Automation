# Playwright E-Commerce Automation

## Project Overview

This project is an end-to-end web automation testing project developed using Python, Playwright, and Pytest.

The project focuses on testing the functionality of the [Automation Exercise](https://automationexercise.com/) e-commerce website. It includes automated test scenarios covering the homepage, user accounts, products, shopping cart, and checkout process.

## Technologies Used

- Python
- Playwright
- Pytest
- Pytest-HTML
- Python-dotenv

## Test Coverage

The project includes automated test scenarios covering:

- Homepage functionality
- User registration and login
- User logout
- Product listing and product details
- Product search
- Product categories and brands
- Shopping cart functionality
- Adding and removing products from the cart
- Updating product quantities
- Checkout functionality
- Delivery and billing address visibility
- Order placement

## Project Structure

```text
Playwright-Ecommerce-Automation/
│
├── tests/
│   ├── test_homepage.py
│   ├── test_products.py
│   └── test_checkout.py
│
├── reports/
│
├── .env
├── .gitignore
├── config.py
├── conftest.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SithmiSahanya/Playwright-Ecommerce-Automation.git
```

### 2. Navigate to the Project Directory

```bash
cd Playwright-Ecommerce-Automation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Playwright Browser

```bash
playwright install chromium
```

### 7. Configure Test Credentials

Create a `.env` file in the project root directory:

```env
TEST_EMAIL=your_test_email
TEST_PASSWORD=your_test_password
```

Replace the example values with valid test account credentials.

**Note:** The `.env` file is excluded from version control to protect sensitive credentials.

## Running the Tests

Run all automated tests:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_homepage.py -v
```

## Generating HTML Test Reports

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

The HTML report provides a detailed overview of test execution results.

## Test Automation Approach

- Used Playwright for browser automation.
- Used Pytest as the testing framework.
- Used assertions to verify expected application behavior.
- Used environment variables to manage test credentials securely.
- Organized test scenarios into separate test modules.

## Application Under Test

[Automation Exercise](https://automationexercise.com/)

## Author

QA Automation Portfolio Project