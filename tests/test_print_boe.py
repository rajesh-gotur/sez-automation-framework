from utils.ocr_engine import OCREngine
from pages.login_page import SEZLoginPage
from utils.logger import get_logger

logger = get_logger()


def test_print_boe(driver, data_config):

    logger.info("BOE Test Started")

    ocr = OCREngine()
    login_page = SEZLoginPage(driver)

    login_page.execute_login(data_config["username"],data_config["password"],ocr).navigate_to_print(data_config["request_id"],data_config["pdf_path"])

    logger.info("BOE Test Completed Successfully")