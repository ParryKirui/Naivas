from selenium.webdriver.common.by import By



class HomePageLocators:
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search'], input[name='search']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], button.search-button")
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".product, .product-card, [data-testid='product-card']")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product-title, .product-name, h2, h3")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.add-to-cart, button[data-testid='add-to-cart'], .add_to_cart_button")
    MINI_CART_COUNT = (By.CSS_SELECTOR, ".cart-count, [data-testid='cart-count']")
    CART_ICON = (By.CSS_SELECTOR, "a[href*='cart'], .cart-link, [data-testid='cart-link']")

class CartPageLocators:
    CART_ROWS = (By.CSS_SELECTOR, "table tbody tr, .cart-item, [data-testid='cart-item']")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "input[type='number'], input.qty")
    INCREASE_QTY_BUTTON = (By.CSS_SELECTOR, "button.qty-plus, .increase, [aria-label*='increase']")
    DECREASE_QTY_BUTTON = (By.CSS_SELECTOR, "button.qty-minus, .decrease, [aria-label*='decrease']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button.remove, a.remove, [data-testid='remove-item']")
    ITEM_SUBTOTAL = (By.CSS_SELECTOR, ".line-total, .subtotal, [data-testid='line-total']")
    CART_TOTAL = (By.CSS_SELECTOR, ".order-total .amount, .cart-total, [data-testid='cart-total']")
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "a[href*='checkout'], button[name='checkout'], [data-testid='checkout']")

class CheckoutLocators:
    FIRST_NAME = (By.NAME, "billing_first_name")
    LAST_NAME = (By.NAME, "billing_last_name")
    PHONE = (By.NAME, "billing_phone")
    EMAIL = (By.NAME, "billing_email")
    ADDRESS_1 = (By.NAME, "billing_address_1")
    CITY = (By.NAME, "billing_city")
    POSTCODE = (By.NAME, "billing_postcode")
    PAYMENT_CASH = (By.CSS_SELECTOR, "input[value='cash'], input[id*='cash'], [data-payment='cash']")
    PLACE_ORDER_BUTTON = (By.CSS_SELECTOR, "button[name='woocommerce_checkout_place_order'], button.place-order, [data-testid='place-order']")
    ORDER_REVIEW = (By.CSS_SELECTOR, "#order_review, .checkout-review-order, [data-testid='order-review']")
    SUCCESS_NOTICE = (By.CSS_SELECTOR, ".woocommerce-notice--success, .order-confirmation, [data-testid='order-success']")
    VALIDATION_ERRORS = (By.CSS_SELECTOR, ".woocommerce-error, .error, .alert-danger, [data-testid='error']")
