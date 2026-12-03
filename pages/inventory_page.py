from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_loaded(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE)).text == "Products"

    def add_backpack_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_BACKPACK)).click()

    def open_cart(self):
        self.driver.find_element(*self.CART_LINK).click()
