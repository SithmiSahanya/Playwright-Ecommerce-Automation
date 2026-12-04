from playwright.sync_api import Page, expect
import uuid
from config import TEST_EMAIL, TEST_PASSWORD

# TC_PW_001: Verify that the homepage opens with the correct title
def test_homepage_title(page: Page):
    page.goto("https://automationexercise.com/")

    expect(page).to_have_title("Automation Exercise")


 # TC_PW_002: Verify that the website logo is visible on the homepage
def test_homepage_logo_visible(page: Page):
    page.goto("https://automationexercise.com/")

    expect(
        page.locator("img[alt='Website for automation practice']")
    ).to_be_visible()


# TC_PW_003: Verify that the Products navigation link is visible
def test_products_link_visible(page: Page):
    page.goto("https://automationexercise.com/")

    expect(page.get_by_role("link", name="Products")).to_be_visible()


# TC_PW_004: Verify that clicking the Products link navigates to the Products page
def test_navigate_to_products_page(page: Page):
    page.goto("https://automationexercise.com/")

    page.get_by_role("link", name="Products").click()

    expect(page).to_have_url("https://automationexercise.com/products")

# TC_PW_005: Verify that the Login page opens successfully
def test_login_page(page: Page):
    # Arrange
    page.goto("https://automationexercise.com/")

    # Act
    page.get_by_role("link", name="Signup / Login").click()

    # Assert
    expect(page).to_have_url("https://automationexercise.com/login")

    expect(page.get_by_text("Login to your account")).to_be_visible()

# TC_PW_006: Verify that Email Address and Password fields are visible
def test_login_form_fields_visible(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Assert
    expect(page.locator('[data-qa="login-email"]')).to_be_visible()

    expect(page.locator('[data-qa="login-password"]')).to_be_visible()

# TC_PW_007: Verify that users can enter email and password
def test_login_form_enter_details(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Act
    page.locator('[data-qa="login-email"]').fill("test@example.com")

    page.locator('[data-qa="login-password"]').fill("Test12345")

    # Assert
    expect(page.locator('[data-qa="login-email"]')).to_have_value("test@example.com")

    expect(page.locator('[data-qa="login-password"]')).to_have_value("Test12345")

# TC_PW_008: Verify that the Login button is visible and enabled
def test_login_button_visible_and_enabled(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Assert
    expect(page.locator('[data-qa="login-button"]')).to_be_visible()

    expect(page.locator('[data-qa="login-button"]')).to_be_enabled()

# TC_PW_009: Verify that a user cannot log in with invalid credentials
def test_login_with_invalid_credentials(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Act
    page.locator('[data-qa="login-email"]').fill("wronguser123@gmail.com")

    page.locator('[data-qa="login-password"]').fill("Wrong12345")

    page.locator('[data-qa="login-button"]').click()

    # Assert
    expect(
        page.get_by_text("Your email or password is incorrect!")
    ).to_be_visible()

# TC_PW_010: Verify that a user can log in with valid credentials
def test_login_with_valid_credentials(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Act
    page.locator('[data-qa="login-email"]').fill(TEST_EMAIL)

    page.locator('[data-qa="login-password"]').fill(TEST_PASSWORD)

    page.locator('[data-qa="login-button"]').click()

    # Assert
    expect(page.get_by_text("Logged in as")).to_be_visible()

# TC_PW_011: Verify that a user can log out successfully
def test_logout(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    page.locator('[data-qa="login-email"]').fill(TEST_EMAIL)

    page.locator('[data-qa="login-password"]').fill(TEST_PASSWORD)

    page.locator('[data-qa="login-button"]').click()

    # Act
    page.get_by_role("link", name="Logout").click()

    # Assert
    expect(page).to_have_url("https://automationexercise.com/login")

    expect(page.get_by_text("Login to your account")).to_be_visible()

# TC_PW_012: Verify that Name and Email fields are visible in the Signup form
def test_signup_form_fields_visible(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Assert
    expect(page.locator('[data-qa="signup-name"]')).to_be_visible()

    expect(page.locator('[data-qa="signup-email"]')).to_be_visible()

# TC_PW_013: Verify that users can enter Name and Email in the Signup form
def test_signup_form_enter_details(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Act
    page.locator('[data-qa="signup-name"]').fill("Test User")

    page.locator('[data-qa="signup-email"]').fill("newuser2026@example.com")

    # Assert
    expect(page.locator('[data-qa="signup-name"]')).to_have_value("Test User")

    expect(page.locator('[data-qa="signup-email"]')).to_have_value(
        "newuser2026@example.com"
    )

# TC_PW_014: Verify that the Signup button is visible and enabled
def test_signup_button_visible_and_enabled(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Assert
    expect(page.locator('[data-qa="signup-button"]')).to_be_visible()

    expect(page.locator('[data-qa="signup-button"]')).to_be_enabled()

# TC_PW_015: Verify Signup with an already registered email
def test_signup_with_existing_email(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Act
    page.locator('[data-qa="signup-name"]').fill("Test User")

    page.locator('[data-qa="signup-email"]').fill(TEST_EMAIL)

    page.locator('[data-qa="signup-button"]').click()

    # Assert
    expect(page.get_by_text("Email Address already exist!")).to_be_visible()

# TC_PW_016: Verify navigation to account information page
def test_navigate_to_account_information(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    # Generate a unique email for each test run
    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    # Act
    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Assert
    expect(page.get_by_text("Enter Account Information")).to_be_visible()

# TC_PW_017: Verify that users can select a title
def test_select_account_title(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator("#id_gender1").check()

    # Assert
    expect(page.locator("#id_gender1")).to_be_checked()

# TC_PW_018: Verify that users can enter their password
def test_enter_account_password(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator('[data-qa="password"]').fill("TestPassword123")

    # Assert
    expect(page.locator('[data-qa="password"]')).to_have_value(
        "TestPassword123"
    )

# TC_PW_019: Verify that users can enter their date of birth
def test_select_date_of_birth(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator('[data-qa="days"]').select_option("15")
    page.locator('[data-qa="months"]').select_option("5")
    page.locator('[data-qa="years"]').select_option("2000")

    # Assert
    expect(page.locator('[data-qa="days"]')).to_have_value("15")
    expect(page.locator('[data-qa="months"]')).to_have_value("5")
    expect(page.locator('[data-qa="years"]')).to_have_value("2000")

# TC_PW_020: Verify users can select the newsletter checkbox
def test_select_newsletter_checkbox(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator("#newsletter").check()

    # Assert
    expect(page.locator("#newsletter")).to_be_checked()

# TC_PW_021: Verify users can select the Special Offers checkbox
def test_select_special_offers_checkbox(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator("#optin").check()

    # Assert
    expect(page.locator("#optin")).to_be_checked()

# TC_PW_022: Verify users can enter their first name and last name
def test_enter_first_and_last_name(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator('[data-qa="first_name"]').fill("John")
    page.locator('[data-qa="last_name"]').fill("Smith")

    # Assert
    expect(page.locator('[data-qa="first_name"]')).to_have_value("John")
    expect(page.locator('[data-qa="last_name"]')).to_have_value("Smith")

# TC_PW_023: Verify users can enter their company name
def test_enter_company_name(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act
    page.locator('[data-qa="company"]').fill("ABC Technologies")

    # Assert
    expect(page.locator('[data-qa="company"]')).to_have_value(
        "ABC Technologies"
    )


# TC_PW_024: Verify that a user can successfully register an account
def test_complete_user_registration(page: Page):

    # Arrange - Open Signup page
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    # Enter Signup details
    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Act - Enter Account Information

    # Select gender
    page.locator("#id_gender1").check()

    # Enter password
    page.locator('[data-qa="password"]').fill("TestPassword123")

    # Select date of birth
    page.locator('[data-qa="days"]').select_option("15")
    page.locator('[data-qa="months"]').select_option("5")
    page.locator('[data-qa="years"]').select_option("2000")

    # Select checkboxes
    page.locator("#newsletter").check()
    page.locator("#optin").check()

    # Enter personal information
    page.locator('[data-qa="first_name"]').fill("John")
    page.locator('[data-qa="last_name"]').fill("Smith")
    page.locator('[data-qa="company"]').fill("ABC Technologies")

    # Enter address information
    page.locator('[data-qa="address"]').fill("123 Main Street")
    page.locator('[data-qa="country"]').select_option(label="India")
    page.locator('[data-qa="state"]').fill("Maharashtra")
    page.locator('[data-qa="city"]').fill("Mumbai")
    page.locator('[data-qa="zipcode"]').fill("400001")
    page.locator('[data-qa="mobile_number"]').fill("9876543210")

    # Submit registration form
    page.locator('[data-qa="create-account"]').click()

    # Assert - Verify successful account creation
    expect(page.get_by_text("Account Created!")).to_be_visible()


# TC_PW_025: Verify that a registered user can delete their account
def test_delete_registered_account(page: Page):

    # Arrange - Register a new user
    page.goto("https://automationexercise.com/login")

    unique_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"

    page.locator('[data-qa="signup-name"]').fill("Test User")
    page.locator('[data-qa="signup-email"]').fill(unique_email)
    page.locator('[data-qa="signup-button"]').click()

    # Fill Account Information
    page.locator("#id_gender1").check()
    page.locator('[data-qa="password"]').fill("TestPassword123")

    page.locator('[data-qa="days"]').select_option("15")
    page.locator('[data-qa="months"]').select_option("5")
    page.locator('[data-qa="years"]').select_option("2000")

    page.locator("#newsletter").check()
    page.locator("#optin").check()

    page.locator('[data-qa="first_name"]').fill("John")
    page.locator('[data-qa="last_name"]').fill("Smith")
    page.locator('[data-qa="company"]').fill("ABC Technologies")

    page.locator('[data-qa="address"]').fill("123 Main Street")
    page.locator('[data-qa="country"]').select_option(label="India")
    page.locator('[data-qa="state"]').fill("Maharashtra")
    page.locator('[data-qa="city"]').fill("Mumbai")
    page.locator('[data-qa="zipcode"]').fill("400001")
    page.locator('[data-qa="mobile_number"]').fill("9876543210")

    # Act - Create account
    page.locator('[data-qa="create-account"]').click()

    # Verify account creation
    expect(page.get_by_text("Account Created!")).to_be_visible()

    # Continue to homepage
    page.locator('[data-qa="continue-button"]').click()

    # Verify user is logged in
    expect(page.get_by_text("Logged in as Test User")).to_be_visible()

    # Delete account
    page.get_by_role("link", name="Delete Account").click()

    # Assert - Verify account deletion
    expect(page.get_by_text("Account Deleted!")).to_be_visible()
