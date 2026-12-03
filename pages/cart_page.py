from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def item_names(self):
        self.wait.until(EC.visibility_of_element_located(self.ITEM_NAME))
        return [item.text for item in self.driver.find_elements(*self.ITEM_NAME)]
