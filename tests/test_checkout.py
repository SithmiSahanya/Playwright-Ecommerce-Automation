from playwright.sync_api import Page, expect
from config import TEST_EMAIL, TEST_PASSWORD

# TC_PW_046: Verify guest users must log in before checkout
def test_guest_user_login_required_for_checkout(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    # Act
    page.locator(".productinfo").first.locator(".add-to-cart").click()
    page.get_by_text("View Cart", exact=True).click()

    page.get_by_text("Proceed To Checkout").click()

    # Assert
    expect(page).to_have_url(
        "https://automationexercise.com/view_cart"
    )
    expect(
        page.get_by_text("Register / Login account to proceed on checkout.")
    ).to_be_visible()
    expect(
        page.get_by_role("link", name="Register / Login")
    ).to_be_visible()

# TC_PW_047: Verify logged-in users can proceed to checkout
def test_logged_in_user_can_proceed_to_checkout(page: Page):

    # Arrange
    page.goto(
        "https://automationexercise.com/login",
        wait_until="domcontentloaded"
    )
    # Login
    page.locator("[data-qa='login-email']").fill(TEST_EMAIL)
    page.locator("[data-qa='login-password']").fill(TEST_PASSWORD)
    page.locator("[data-qa='login-button']").click()
    # Assert successful login
    expect(page.get_by_text("Logged in as")).to_be_visible()
    # Add product to cart
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    page.locator(".productinfo").first.locator(".add-to-cart").click()
    # Open cart
    page.get_by_text("View Cart", exact=True).click()
    # Proceed to checkout
    page.get_by_text("Proceed To Checkout").click()
    # Assert checkout page details
    expect(page).to_have_url(
        "https://automationexercise.com/checkout"
    )

    expect(page.get_by_text("Address Details")).to_be_visible()
    expect(page.get_by_text("Review Your Order")).to_be_visible()

    # Verify delivery address
    delivery_address = page.locator("#address_delivery")

    expect(delivery_address).to_be_visible()

    # Verify billing address
    billing_address = page.locator("#address_invoice")

    expect(billing_address).to_be_visible()

# TC_PW_048: Verify product details in checkout order review
def test_verify_product_details_in_checkout(page: Page):

    # Arrange
    page.goto(
        "https://automationexercise.com/login",
        wait_until="domcontentloaded"
    )

    # Login
    page.locator("[data-qa='login-email']").fill(TEST_EMAIL)
    page.locator("[data-qa='login-password']").fill(TEST_PASSWORD)
    page.locator("[data-qa='login-button']").click()

    # Assert successful login
    expect(page.get_by_text("Logged in as")).to_be_visible()

    # Clear existing cart items
    page.goto(
        "https://automationexercise.com/view_cart",
        wait_until="domcontentloaded"
    )

    delete_buttons = page.locator(".cart_quantity_delete")

    while delete_buttons.count() > 0:
        current_count = delete_buttons.count()
        delete_buttons.first.click()
        expect(delete_buttons).to_have_count(current_count - 1)

    # Add product to cart
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    page.locator(".productinfo").first.locator(".add-to-cart").click()

    # Open cart
    page.get_by_text("View Cart", exact=True).click()

    # Proceed to checkout
    page.get_by_text("Proceed To Checkout").click()

    # Verify checkout page
    expect(page).to_have_url(
        "https://automationexercise.com/checkout"
    )

    # Verify product details in order review
    product = page.locator("#product-1")

    expect(product).to_be_visible()
    expect(product).to_contain_text("Blue Top")
    expect(product).to_contain_text("Women")
    expect(product).to_contain_text("Tops")
    expect(product).to_contain_text("Rs. 500")

    # Verify product quantity
    expect(
        product.locator(".cart_quantity")
    ).to_contain_text("1")

    # Verify product total price
    expect(
        product.locator(".cart_total_price")
    ).to_have_text("Rs. 500")

# TC_PW_050: Verify successful order placement
def test_successful_order_placement(page: Page):

    # Arrange
    page.goto(
        "https://automationexercise.com/login",
        wait_until="domcontentloaded"
    )

    # Login
    page.locator("[data-qa='login-email']").fill(TEST_EMAIL)
    page.locator("[data-qa='login-password']").fill(TEST_PASSWORD)
    page.locator("[data-qa='login-button']").click()

    expect(page.get_by_text("Logged in as")).to_be_visible()

    # Clear existing cart items
    page.goto(
        "https://automationexercise.com/view_cart",
        wait_until="domcontentloaded"
    )

    delete_buttons = page.locator(".cart_quantity_delete")

    while delete_buttons.count() > 0:
        current_count = delete_buttons.count()
        delete_buttons.first.click()
        expect(delete_buttons).to_have_count(current_count - 1)

    # Add product to cart
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    expect(page.locator(".productinfo").first).to_be_visible(timeout=15000)
    page.locator(".productinfo").first.locator(".add-to-cart").click()

    # Open cart
    page.get_by_text("View Cart", exact=True).click()

    # Proceed to checkout
    page.get_by_text("Proceed To Checkout").click()

    expect(page).to_have_url(
        "https://automationexercise.com/checkout"
    )

    # Enter order comment and place order
    page.locator("textarea[name='message']").fill(
        "Please deliver the order carefully."
    )

    page.get_by_role("link", name="Place Order").click()

    # Enter payment details
    page.locator("[data-qa='name-on-card']").fill("Test User")
    page.locator("[data-qa='card-number']").fill("1234567890123456")
    page.locator("[data-qa='cvc']").fill("123")
    page.locator("[data-qa='expiry-month']").fill("12")
    page.locator("[data-qa='expiry-year']").fill("2028")

    # Confirm order
    page.get_by_role("button", name="Pay and Confirm Order").click()

    # Verify successful order placement
    expect(
        page.get_by_role("heading", name="Order Placed!")
    ).to_be_visible()

    expect(
        page.get_by_text(
            "Congratulations! Your order has been confirmed!"
        )
    ).to_be_visible()