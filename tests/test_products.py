from playwright.sync_api import Page, expect


# TC_PW_026: Verify users can navigate to the Products page
def test_navigate_to_products_page(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/")

    # Act
    page.locator('a[href="/products"]').click()

    # Assert
    expect(page).to_have_url("https://automationexercise.com/products")
    expect(page.get_by_text("All Products")).to_be_visible()

# TC_PW_027: Verify users can navigate to the Cart page
def test_navigate_to_cart_page(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/")

    # Act
    page.get_by_role("link", name="Cart").click()

    # Assert
    expect(page).to_have_url("https://automationexercise.com/view_cart")

# TC_PW_028: Verify the first product details are displayed
def test_first_product_details(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    first_product = page.locator(".productinfo").first

    # Assert
    expect(first_product).to_be_visible()
    expect(first_product.locator("p")).to_have_text("Blue Top")
    expect(first_product.locator("h2")).to_have_text("Rs. 500")
    expect(first_product.locator("img")).to_be_visible()

# TC_PW_029: Verify users can add a product to the cart
def test_add_product_to_cart(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    first_product = page.locator(".productinfo").first
    first_product.locator(".add-to-cart").click()

    # Assert
    expect(page.get_by_text("Added!", exact=True)).to_be_visible()
    expect(
        page.get_by_text("Your product has been added to cart.")
    ).to_be_visible()

# TC_PW_030: Verify the added product appears correctly in the cart
def test_verify_product_in_cart(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    first_product = page.locator(".productinfo").first
    first_product.locator(".add-to-cart").click()

    page.get_by_text("View Cart", exact=True).click()

    # Assert
    cart_product = page.locator("#product-1")

    expect(cart_product).to_be_visible()
    expect(cart_product.locator(".cart_description h4")).to_have_text("Blue Top")
    expect(cart_product.locator(".cart_price p")).to_have_text("Rs. 500")
    expect(cart_product.locator(".cart_quantity button")).to_have_text("1")
    expect(cart_product.locator(".cart_total_price")).to_have_text("Rs. 500")

# TC_PW_031: Verify users can change product quantity
def test_change_product_quantity(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/product_details/1")

    # Act
    quantity_input = page.locator("#quantity")
    quantity_input.fill("2")

    # Assert
    expect(quantity_input).to_have_value("2")

# TC_PW_032: Verify users can add multiple quantities to cart
def test_add_multiple_quantities_to_cart(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/product_details/1")

    # Act
    page.locator("#quantity").fill("2")
    page.get_by_role("button", name="Add to cart").click()

    page.get_by_text("View Cart", exact=True).click()

    # Assert
    cart_product = page.locator("#product-1")

    expect(cart_product).to_be_visible()
    expect(cart_product.locator(".cart_quantity button")).to_have_text("2")
    expect(cart_product.locator(".cart_total_price")).to_have_text("Rs. 1000")

# TC_PW_033: Verify users can remove a product from the cart
def test_remove_product_from_cart(page: Page):

    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    first_product = page.locator(".productinfo").first
    first_product.locator(".add-to-cart").click()

    page.get_by_text("View Cart", exact=True).click()

    # Remove the product
    page.locator(".cart_quantity_delete").click()

    # Assert
    expect(page.get_by_text("Cart is empty!")).to_be_visible()

# TC_PW_034: Verify users can search for products
def test_search_product(page: Page):
    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    page.locator("#search_product").fill("Blue Top")
    page.locator("#submit_search").click()

    # Assert
    expect(page.get_by_text("Searched Products")).to_be_visible()
    expect(page.locator(".productinfo p").filter(has_text="Blue Top").first).to_be_visible()

# TC_PW_035: Verify searching for a non-existing product
def test_search_non_existing_product(page: Page):
    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    page.locator("#search_product").fill("XYZ12345")
    page.locator("#submit_search").click()

    # Assert
    expect(page.get_by_text("Searched Products")).to_be_visible()
    expect(page.locator(".productinfo")).to_have_count(0)

# TC_PW_036: Verify product search using a partial product name
def test_search_product_using_partial_name(page: Page):
    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    page.locator("#search_product").fill("Blue")
    page.locator("#submit_search").click()

    # Assert
    expect(page.get_by_text("Searched Products")).to_be_visible()
    expect(
        page.locator(".productinfo p").filter(has_text="Blue Top").first
    ).to_be_visible()

# TC_PW_037: Verify product search is case-insensitive
def test_search_product_using_lowercase(page: Page):
    # Arrange
    page.goto("https://automationexercise.com/products")

    # Act
    page.locator("#search_product").fill("blue top")
    page.locator("#submit_search").click()

    # Assert
    expect(page.get_by_text("Searched Products")).to_be_visible()
    expect(
        page.locator(".productinfo p").filter(has_text="Blue Top").first
    ).to_be_visible()

# TC_PW_038: Verify users can navigate product categories
def test_navigate_product_category(page: Page):
    # Arrange
    page.goto("https://automationexercise.com/products", wait_until="domcontentloaded")

    # Act
    page.get_by_role("link", name="Women").click()
    page.get_by_role("link", name="Dress").click()

    # Assert
    expect(page.get_by_text("Women - Dress Products")).to_be_visible()

# TC_PW_039: Verify users can navigate products by brand
def test_navigate_products_by_brand(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    # Act
    page.get_by_role("link", name="Polo").click()

    # Assert
    expect(page.get_by_text("Brand - Polo Products")).to_be_visible()

# TC_PW_040: Verify users can navigate to product details
def test_navigate_to_product_details(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    
    # Wait until products are loaded
    expect(page.locator(".productinfo").first).to_be_visible()

    # Click the first product's details link
    page.locator("a[href*='/product_details/']").first.click()

    # Assert
    expect(page).to_have_url(
        "https://automationexercise.com/product_details/1"
    )
    expect(page.locator(".product-information")).to_be_visible()

# TC_PW_041: Verify product information is displayed
def test_verify_product_details_information(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/product_details/1",
        wait_until="domcontentloaded"
    )

    # Assert
    product_info = page.locator(".product-information")

    expect(product_info).to_be_visible()
    expect(product_info.locator("h2")).to_have_text("Blue Top")
    expect(product_info.get_by_text("Category: Women > Tops")).to_be_visible()
    expect(product_info.get_by_text("Rs. 500")).to_be_visible()
    expect(product_info.get_by_text("Availability:")).to_be_visible()
    expect(product_info.get_by_text("Condition:")).to_be_visible()
    expect(product_info.get_by_text("Brand:")).to_be_visible()

# TC_PW_042: Verify default product quantity is 1
def test_default_product_quantity(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/product_details/1",
        wait_until="domcontentloaded"
    )

    # Act
    quantity_input = page.locator("#quantity")

    # Assert
    expect(quantity_input).to_be_visible()
    expect(quantity_input).to_have_value("1")

# TC_PW_043: Verify users can add multiple different products to cart
def test_add_multiple_different_products_to_cart(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    # Act
    products = page.locator(".productinfo")

    products.nth(0).locator(".add-to-cart").click()
    page.get_by_text("Continue Shopping", exact=True).click()

    products.nth(1).locator(".add-to-cart").click()
    page.get_by_text("View Cart", exact=True).click()

    # Assert
    expect(page.locator("#product-1")).to_be_visible()
    expect(page.locator("#product-2")).to_be_visible()
    expect(page.locator(".cart_info tbody tr")).to_have_count(2)

# TC_PW_044: Verify cart contents remain after page refresh
def test_cart_persistence_after_refresh(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    # Act
    page.locator(".productinfo").first.locator(".add-to-cart").click()
    page.get_by_text("View Cart", exact=True).click()

    # Refresh the cart page
    page.reload(wait_until="domcontentloaded")

    # Assert
    cart_product = page.locator("#product-1")

    expect(cart_product).to_be_visible()
    expect(cart_product.locator(".cart_description h4")).to_have_text("Blue Top")
    expect(cart_product.locator(".cart_quantity button")).to_have_text("1")

# TC_PW_045: Verify cart total for multiple different products
def test_cart_total_for_multiple_products(page: Page):
    # Arrange
    page.goto(
        "https://automationexercise.com/products",
        wait_until="domcontentloaded"
    )

    # Act
    products = page.locator(".productinfo")

    products.nth(0).locator(".add-to-cart").click()
    page.get_by_text("Continue Shopping", exact=True).click()

    products.nth(1).locator(".add-to-cart").click()
    page.get_by_text("View Cart", exact=True).click()

    # Assert
    cart_rows = page.locator(".cart_info tbody tr")

    expect(cart_rows).to_have_count(2)

    first_total = cart_rows.nth(0).locator(".cart_total_price")
    second_total = cart_rows.nth(1).locator(".cart_total_price")

    expect(first_total).to_have_text("Rs. 500")
    expect(second_total).to_have_text("Rs. 400")

    