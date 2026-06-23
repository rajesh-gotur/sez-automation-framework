import os
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from pages.dashboard_page import SEZDashboardPage
from utils.logger import get_logger


logger = get_logger()

class SEZLoginPage(BasePage):
    # Element Locators
    USER_FIELD = (By.ID, "txtUserName")
    PASS_FIELD = (By.ID, "txtPassword")
    CAPTCHA_IMG = (By.ID, "captchaControlRevamp_imgCaptcha")

    # --- PRO TIP: Double check these two alternative selectors if the text field fails ---
    CAPTCHA_BOX = (By.ID, "captchaControlRevamp_txtUserInput")
    LOGIN_BUTTON = (By.ID, "btnLoginButton")

    def execute_login(self, user, pwd, ocr_engine):
        logger.info("[Login Page] Entering username...")
        self.type(self.USER_FIELD, user)

        logger.info("[Login Page] Entering password...")
        self.type(self.PASS_FIELD, pwd)

        # Capture CAPTCHA snapshot image area context
        raw_path = os.path.join("screenshots", "raw.png")
        logger.info("[Login Page] Snapping CAPTCHA window layout area...")
        self.capture_element(self.CAPTCHA_IMG, raw_path)

        # Deep learning extraction call
        token = ocr_engine.resolve_captcha(raw_path)
        logger.info(f"[AI Engine] CAPTCHA Extracted: {token}")

        # Custom message if token is blank
        if not token:
            logger.warning("[Warning] OCR returned empty string. The field might timeout if invalid.")

        logger.info(f"[Login Page] Attempting to find and type into CAPTCHA box: {self.CAPTCHA_BOX}")
        try:
            self.type(self.CAPTCHA_BOX, token)
        except Exception as e:
            # Captures exact page URL state if element is missing to check for bad transitions
            logger.warning(
                f"[Error] Failed to input token string into field element locator. Current URL: {self.driver.current_url}")
            raise e

        print("[Login Page] Clicking sign-in form action trigger...")
        self.click(self.LOGIN_BUTTON)

        dashboard = SEZDashboardPage(self.driver)

        dashboard.handle_alert_if_present()

        return dashboard