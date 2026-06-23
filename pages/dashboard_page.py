from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from utils.logger import get_logger
from time import sleep
import os

logger = get_logger()

class SEZDashboardPage(BasePage):
    # --- Element Locators ----
    REPORTS_BUTTON = (By.XPATH,"//a[text()='Reports']")
    TRADE_DATA = (By.ID,"ctl00_DefaultContent_hpTradeData")
    FROM_DATE = (By.ID,"ctl00_DefaultContent_dtFromDt_txtMaskedDate")
    TO_DATE = (By.ID,"ctl00_DefaultContent_dtToDate_txtMaskedDate")
    EXPORT_BUTTON = (By.ID,"ctl00_DefaultContent_btnSearch")
    MODULE_DROPDOWN = (By.ID,"ctl00_DefaultContent_ddlModuleName")
    LOGOUT_BUTTON = (By.ID,"ctl00_LoginStatus")
    SEARCH_REQUEST_BUTTON = (By.XPATH,"//a[text()='Search Request']")
    CLEAR_FROM_DATE = (By.XPATH,"(//button[@class='x-clear'])[1]")
    CLEAR_TO_DATE = (By.XPATH,"(//button[@class='x-clear'])[2]")
    REQUEST_ID_TEXTFIELD = (By.ID,"ctl00_DefaultContent_txtRequestID")
    SEARCH_BUTTON = (By.ID,"ctl00_DefaultContent_btnSearch")
    REQ_ID_LINK = "//a[text()='{}']"
    PRINT_BUTTON = (By.ID,"ctl00_DefaultContent_btnPrintBOE")
    VIEW_PRINT = (By.ID,"ctl00_DefaultContent_btnPrintBOE")
    ORIGINAL_CHECKBOX = (By.ID,"cbNo_0")
    OK_BUTTON = (By.XPATH,"//input[@value='OK']")
    PRINT_IFRAME = (By.ID, "dialog-body")




    def navigate_to_export_excel(self,from_date,to_date):
        self.close_tour_popup()
        logger.info("Tour popup closed")

        self.js_click(self.REPORTS_BUTTON)
        logger.info("Reports menu clicked")

        self.close_tour_popup()

        self.js_click(self.TRADE_DATA)
        logger.info("Clicked on TRADE DATA BUTTON")

        self.select_dropdown(self.MODULE_DROPDOWN,"BILL OF ENTRY")
        logger.info("Dropdown Selected : 'BILL OF ENTRY' ")

        self.enter_date(self.FROM_DATE, from_date)
        self.enter_date(self.TO_DATE, to_date)
        logger.info("Selected From date and To date")

        self.click(self.EXPORT_BUTTON)
        logger.info("Downloaded EXCEL REPORT")

        logger.info("Waiting to Finish Download of 'BILL OF ENTRY'")
        sleep(5)

        self.select_dropdown(self.MODULE_DROPDOWN, "DTA SALE")
        logger.info("Dropdown Selected : 'DTA SALE' ")

        self.click(self.EXPORT_BUTTON)
        logger.info("Downloaded EXCEL REPORT")

        self.click(self.LOGOUT_BUTTON)
        logger.info("Successfully Logged out")

        return self

    def navigate_to_print(self,req_id,pdf_path):
        self.close_tour_popup()
        logger.info("POPUP IS CLOSED")

        self.click(self.SEARCH_REQUEST_BUTTON)

        self.close_tour_popup()
        logger.info("POPUP IS CLOSED")

        self.click(self.CLEAR_FROM_DATE)
        self.click(self.CLEAR_TO_DATE)

        self.set_text_by_js(self.REQUEST_ID_TEXTFIELD,req_id)
        self.click(self.SEARCH_BUTTON)

        req_link = (By.XPATH,self.REQ_ID_LINK.format(req_id))
        self.click(req_link)

        self.scroll_to_element(self.VIEW_PRINT)
        self.click(self.VIEW_PRINT)

        logger.info("Switching to Print iframe")
        self.switch_to_frame(self.PRINT_IFRAME)
        logger.info("Inside iframe")

        self.click(self.ORIGINAL_CHECKBOX)
        logger.info("Original selected")

        self.click(self.OK_BUTTON)
        logger.info("OK clicked")

        self.switch_to_default_content()
        main_window = self.driver.current_window_handle

        self.switch_to_last_tab()

        self.wait.until(lambda d:"BOEPrintForm" in d.current_url)

        pdf_file = os.path.join(pdf_path,f"{req_id}.pdf")
        self.save_page_as_pdf(pdf_file)
        self.verify_file_exists(pdf_file)
        self.driver.close()

        self.driver.switch_to.window(main_window)

        self.click(self.LOGOUT_BUTTON)
        logger.info("Successfully Logged out")

        return self






