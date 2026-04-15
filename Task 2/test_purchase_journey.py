import os
import time
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver import ChromeOptions
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from config import BASE_URL, BILLING_DETAILS, TEST_DATA
from locators import HomePageLocators as H, CartPageLocators as C, CheckoutLocators as CO


#SCREENSHOT_DIR = Path(__file__).parent / "screenshots"
#SCREENSHOT_DIR.mkdir(exist_ok=True)


#def save_screenshot(driver, name: str) -> str:
#   path = SCREENSHOT_DIR / f"{int(time.time())}_{name}.png"
#    driver.save_screenshot(str(path))
#    return str(path)


@pytest.fixture
def driver():
    options = ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
   

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open(self, url):
        self.driver.get(url)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value, clear_first=True):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        if clear_first:
            element.clear()
        element.send_keys(value)
        return element

    def text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text.strip()

    def elements(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)


class HomePage(BasePage):
    def search_product(self, term):
        search = self.type(H.SEARCH_INPUT, term)
        search.send_keys(Keys.ENTER)
        try:
            self.click(H.SEARCH_BUTTON)
        except Exception:
            pass

    def add_first_matching_product_to_cart(self, keyword):
        cards = self.elements(H.PRODUCT_CARDS)
        for card in cards:
            name = card.find_element(*H.PRODUCT_NAME).text.strip().lower()
            if keyword.lower() in name:
                card.find_element(*H.ADD_TO_CART_BUTTON).click()
                return name
        raise AssertionError(f"No product matching '{keyword}' was found in the search results.")

    def open_cart(self):
        self.click(H.CART_ICON)


class CartPage(BasePage):
    def get_first_row(self):
        rows = self.elements(C.CART_ROWS)
        assert rows, "Expected at least one item in the cart, but the cart appears empty."
        return rows[0]

    def increase_quantity_for_first_item(self):
        row = self.get_first_row()
        try:
            row.find_element(*C.INCREASE_QTY_BUTTON).click()
        except Exception:
            qty = row.find_element(*C.QUANTITY_INPUT)
            current = int(qty.get_attribute("value") or "1")
            qty.clear()
            qty.send_keys(str(current + 1))
            qty.send_keys(Keys.TAB)

    def get_first_item_quantity(self):
        row = self.get_first_row()
        qty = row.find_element(*C.QUANTITY_INPUT)
        return int(qty.get_attribute("value") or "0")

    def proceed_to_checkout(self):
        self.click(C.CHECKOUT_BUTTON)


class CheckoutPage(BasePage):
    def fill_billing_details(self, details):
        self.type(CO.FIRST_NAME, details["first_name"])
        self.type(CO.LAST_NAME, details["last_name"])
        self.type(CO.PHONE, details["phone"])
        self.type(CO.EMAIL, details["email"])
        self.type(CO.ADDRESS_1, details["address_1"])
        self.type(CO.CITY, details["city"])
        self.type(CO.POSTCODE, details["postcode"])

    def select_cash_payment(self):
        self.click(CO.PAYMENT_CASH)

    def place_order(self):
        self.click(CO.PLACE_ORDER_BUTTON)

    def wait_for_order_review(self):
        self.wait.until(EC.visibility_of_element_located(CO.ORDER_REVIEW))

    def assert_success(self):
        success = self.text(CO.SUCCESS_NOTICE)
        assert success, "Expected a visible order success message after placing the order."
        return success


def test_complete_purchase_journey_cash(driver):
