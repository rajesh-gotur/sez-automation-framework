from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from utils.logger import get_logger
import base64
import os

logger = get_logger()
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    def click(self, locator):
        element = self.wait.until(
            EC.presence_of_element_located(locator))
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();",element)

    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def capture_element(self, locator, save_path):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.screenshot(save_path)

    def send_keys(self,locator,value):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(value)
        except TimeoutException:
            raise Exception(f"Element not visible for input: {locator}")

    def close_tour_popup(self):
        try:
            self.driver.execute_script("""document.querySelectorAll('.driver-overlay, .driver-popover').forEach(el => el.remove());""")
            logger.info("Tour popup removed")
        except Exception as e:
            logger.warning(f"Unable to remove tour popup: {e}")

    def js_click(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();",element)

    def select_dropdown(self, locator, text):
        dropdown = Select(WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable(locator)))
        dropdown.select_by_visible_text(text)

    def scroll_to_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",element)
        return element

    def switch_to_last_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def save_page_as_pdf(self, file_path):
        pdf_data = self.driver.execute_cdp_cmd("Page.printToPDF",{"printBackground": True,"landscape": False})
        with open(file_path, "wb") as f:
            f.write(base64.b64decode(pdf_data["data"]))

    def verify_file_exists(self, file_path):
        if not os.path.exists(file_path):
            raise Exception(f"PDF file was not created: {file_path}")
        print(f"PDF Successfully Created: {file_path}")

    def switch_to_frame(self, locator):
        frame = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.switch_to.frame(frame)

    def switch_to_default_content(self):
        self.driver.switch_to.default_content()

    def handle_alert_if_present(self):

        try:
            alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            logger.warning(f"Alert Found: {alert.text}")
            alert.accept()
            logger.info("Alert Accepted")
        except TimeoutException:
            pass

    def set_value_by_js(self, locator, value):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].value = arguments[1];",element,value)

    def enter_date(self, locator, value):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("""
            arguments[0].removeAttribute('readonly');
            arguments[0].value = arguments[1];""",element,value)

    def set_text_by_js(self, locator, value):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("""arguments[0].value = arguments[1];arguments[0].dispatchEvent(new Event('change', { bubbles: true }));""",element,value)

