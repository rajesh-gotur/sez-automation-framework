from utils.ocr_engine import OCREngine
from pages.login_page import SEZLoginPage


def test_login(driver, data_config):
    """Verifies end-to-end SEZ authentication and automated report export workflows."""
    ocr = OCREngine()
    login_page = SEZLoginPage(driver)

    print("\n[Executing] Initializing login workflow...")

    # The clean, readable Fluent Automation Chain
    login_page.execute_login(data_config["username"], data_config["password"], ocr)\
              .navigate_to_export_excel(data_config["from_date"], data_config["to_date"])

    print("[Success] Pipeline execution finalized.")






