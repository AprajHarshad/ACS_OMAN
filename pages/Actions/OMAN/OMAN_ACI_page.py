from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from pages.Locators.PCS.Locators import Locators
from pages.Locators.LCCT.LCCT_Locators import Locators
from pages.Locators.OMAN.OMAN_Locators import Locators
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from datetime import datetime, timedelta
from selenium.common.exceptions import ElementClickInterceptedException
import time
import random
import string
import os

# Format today's date as DD-MM-YYYY
today_date = datetime.now().strftime("%d-%m-%Y")

class ACIPage:

    # ✅ Define at class level so it's always available
    random_suffix = None  

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10) 
        # self.url = "https://app-pcs-next-ui-dev-centralindia-01-hkcbeggugrauggcc.centralindia-01.azurewebsites.net/"
        # self.url = "https://uatlcct.kalelogistics.com/login"
        # self.url = "https://acsuatoman.kalelogistics.com/login" 
        self.url = "https://acsuat.omanports.om/"       

    def open(self):
        self.driver.get(self.url)

    # ====================================================================================================
    # INTERNAL ACTION UTILITIES (Pattern A – Full OMAN Style)
    # ====================================================================================================

    def _enter_text(self, xpath, value, field_name):
        try:
            element = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            element.clear()
            element.send_keys(value)
            print(f"✅ Entered {field_name}: {value}")
        except Exception as e:
            print(f"❌ Failed to enter {field_name}: {str(e)}")
            raise

    def _enter_textarea(self, xpath, value, field_name):
        try:
            element = self.wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            element.clear()
            element.send_keys(value)
            print(f"✅ Entered {field_name}: {value}")
        except Exception as e:
            print(f"❌ Failed to enter {field_name} (textarea): {str(e)}")
            raise

    def _click(self, xpath, field_name):
        try:
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            try:
                element.click()
            except ElementClickInterceptedException:
                self.driver.execute_script("arguments[0].click();", element)
            print(f"✅ Clicked {field_name}")
        except Exception as e:
            print(f"❌ Failed to click {field_name}: {str(e)}")
            raise

    def _dropdown_select(self, input_xpath, item_text, field_name):
        try:
            # Click dropdown
            input_el = self.wait.until(EC.element_to_be_clickable((By.XPATH, input_xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", input_el)
            input_el.click()

            # Select item
            item_xpath = f"//igx-select-item//span[contains(text(), '{item_text}')]"
            item_el = self.wait.until(EC.element_to_be_clickable((By.XPATH, item_xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", item_el)
            item_el.click()

            print(f"✅ Selected {field_name}: {item_text}")
        except Exception as e:
            print(f"❌ Failed to select {field_name}: {str(e)}")
            raise

    # ====================================================================================================
    # EXPORT ACI (START)
    # ====================================================================================================

    def click_export_aci_link(self):
        self._click("//a[contains(text(),'ACI') or contains(text(),'Export ACI')]", "Export ACI link")

    def enter_aci_prefix(self, value):
        self._enter_text("//label[contains(text(),'Prefix')]/ancestor::igx-input-group//input", value, "ACI Prefix")

    def enter_aci_awb_number(self, value):
        self._enter_text("//label[contains(text(),'AWB')]/ancestor::igx-input-group//input", value, "ACI AWB Number")

    def enter_aci_destination(self, value):
        self._enter_text("//label[contains(text(),'Destination')]/ancestor::igx-input-group//input", value, "ACI Destination")

    def enter_aci_pieces(self, value):
        self._enter_text("//label[contains(text(),'Pieces')]/ancestor::igx-input-group//input", value, "ACI Pieces")

    def enter_aci_weight(self, value):
        self._enter_text("//label[contains(text(),'Weight')]/ancestor::igx-input-group//input", value, "ACI Weight")

    def enter_aci_shc(self, value):
        self._enter_text("//label[contains(text(),'SHC')]/ancestor::igx-input-group//input", value, "ACI SHC")

    def enter_aci_commodity(self, value):
        self._enter_text("//label[contains(text(),'Commodity')]/ancestor::igx-input-group//input", value, "ACI Commodity")

    def enter_aci_hscc(self, value):
        self._enter_text("//label[contains(text(),'HSCC')]/ancestor::igx-input-group//input", value, "ACI HSCC")

    def enter_cargo_description(self, value):
        self._textarea("//label[contains(text(),'Cargo Description')]/ancestor::igx-input-group//textarea", value, "Cargo Description")

    # ====================================================================================================
    # SHIPPER DETAILS (START)
    # ====================================================================================================

    def enter_shipper_code(self, value):
        self._enter_text("//label[contains(text(),'Shipper Code')]/ancestor::igx-input-group//input", value, "Shipper Code")

    def select_shipper_name(self, value):
        self._dropdown_select("//label[contains(text(),'Shipper Name')]/ancestor::igx-input-group//input", value, "Shipper Name")

    def enter_place(self, value):
        self._enter_text("//label[normalize-space()='Place']/ancestor::igx-input-group//input", value, "Place")

    def enter_street_address_1(self, value):
        self._enter_text("//label[contains(text(),'Street Address 1')]/ancestor::igx-input-group//input", value, "Street Address 1")

    def enter_address_2(self, value):
        self._enter_text("//label[contains(text(),'Address 2')]/ancestor::igx-input-group//input", value, "Address 2")

    def enter_address_area(self, value):
        self._enter_text("//label[contains(text(),'Area')]/ancestor::igx-input-group//input", value, "Address Area")

    def enter_phone(self, value):
        self._enter_text("//label[contains(text(),'Phone')]/ancestor::igx-input-group//input", value, "Phone")

    def enter_email(self, value):
        self._enter_text("//label[contains(text(),'Email')]/ancestor::igx-input-group//input", value, "Email")

    def enter_fax_number(self, value):
        self._enter_text("//label[contains(text(),'Fax')]/ancestor::igx-input-group//input", value, "Fax Number")

    def enter_account_number(self, value):
        self._enter_text("//label[contains(text(),'Account Number')]/ancestor::igx-input-group//input", value, "Account Number")

    def enter_pin_code(self, value):
        self._enter_text("//label[contains(text(),'Pin Code')]/ancestor::igx-input-group//input", value, "Pin Code")

    def enter_address_block(self, value):
        self._textarea("//label[contains(text(),'Address Block')]/ancestor::igx-input-group//textarea", value, "Address Block")

    def enter_other_city_code(self, value):
        self._enter_text("//label[contains(text(),'Other City Code')]/ancestor::igx-input-group//input", value, "Other City Code")

    # ====================================================================================================
    # CONSIGNEE DETAILS (START)
    # ====================================================================================================

    def enter_consignee_code(self, value):
        self._enter_text("//label[contains(text(),'Consignee Code')]/ancestor::igx-input-group//input", value, "Consignee Code")

    def select_consignee_name(self, value):
        self._dropdown_select("//label[contains(text(),'Consignee Name')]/ancestor::igx-input-group//input", value, "Consignee Name")

    def enter_consignee_place(self, value):
        self._enter_text("//label[normalize-space()='Place']/ancestor::igx-input-group//input", value, "Consignee Place")

    def enter_consignee_street1(self, value):
        self._enter_text("//label[contains(text(),'Street Address 1')]/ancestor::igx-input-group//input", value, "Consignee Street 1")

    def enter_consignee_street2(self, value):
        self._enter_text("//label[contains(text(),'Street Address 2')]/ancestor::igx-input-group//input", value, "Consignee Street 2")

    def enter_consignee_address_area(self, value):
        self._enter_text("//label[contains(text(),'Address Area')]/ancestor::igx-input-group//input", value, "Consignee Address Area")

    def enter_consignee_phone(self, value):
        self._enter_text("//label[contains(text(),'Phone')]/ancestor::igx-input-group//input", value, "Consignee Phone")

    def enter_consignee_email(self, value):
        self._enter_text("//label[contains(text(),'Email')]/ancestor::igx-input-group//input", value, "Consignee Email")

    def enter_consignee_fax(self, value):
        self._enter_text("//label[contains(text(),'Fax')]/ancestor::igx-input-group//input", value, "Consignee Fax")

    def enter_consignee_account(self, value):
        self._enter_text("//label[contains(text(),'Account Number')]/ancestor::igx-input-group//input", value, "Consignee Account Number")

    def enter_consignee_pin(self, value):
        self._enter_text("//label[contains(text(),'Pin Code')]/ancestor::igx-input-group//input", value, "Consignee Pin Code")

    def enter_consignee_address_block(self, value):
        self._textarea("//label[contains(text(),'Address Block')]/ancestor::igx-input-group//textarea", value, "Consignee Address Block")

    def enter_consignee_other_city_code(self, value):
        self._enter_text("//label[contains(text(),'Other City Code')]/ancestor::igx-input-group//input", value, "Consignee Other City Code")

    # ====================================================================================================
    # NOTIFY PARTY DETAILS (START)
    # ====================================================================================================

    def select_same_as_consignee(self):
        self._click("//label[contains(text(),'Same As Consignee')]/ancestor::div//input", "Same As Consignee checkbox")

    # ====================================================================================================
    # ORIGIN AGENT DETAILS (START)
    # ====================================================================================================

    def enter_agent_name(self, value):
        self._enter_text("//label[contains(text(),'Agent Name')]/ancestor::igx-input-group//input", value, "Agent Name")

    def enter_agent_account_number(self, value):
        self._enter_text("//label[contains(text(),'Agent Account Number')]/ancestor::igx-input-group//input", value, "Agent Account Number")

    def enter_agent_iata_code(self, value):
        self._enter_text("//label[contains(text(),'IATA Code')]/ancestor::igx-input-group//input", value, "Agent IATA Code")

    def enter_cass_code(self, value):
        self._enter_text("//label[contains(text(),'CASS Code')]/ancestor::igx-input-group//input", value, "CASS Code")

    def enter_agent_participant_id(self, value):
        self._enter_text("//label[contains(text(),'Participant Id')]/ancestor::igx-input-group//input", value, "Agent Participant ID")

    def select_agent_city(self, value):
        self._dropdown_select("//label[contains(text(),'City')]/ancestor::igx-input-group//input", value, "Agent City")

    # ====================================================================================================
    # OTHER DETAILS (START)
    # ====================================================================================================

    def enter_place_of_execution(self, value):
        self._enter_text("//label[contains(text(),'Place of Execution')]/ancestor::igx-input-group//input", value, "Place of Execution")

    def enter_digital_signature(self, value):
        self._enter_text("//label[contains(text(),'Digital Signature')]/ancestor::igx-input-group//input", value, "Digital Signature")

    def enter_handling_information(self, value):
        self._textarea("//label[contains(text(),'Handling Information')]/ancestor::igx-input-group//textarea", value, "Handling Information")

    def enter_special_service_request(self, value):
        self._textarea("//label[contains(text(),'Special Service Request')]/ancestor::igx-input-group//textarea", value, "Special Service Request")

    def enter_optional_shipping_info_1(self, value):
        self._textarea("//label[contains(text(),'Optional Shipping Information 1')]/ancestor::igx-input-group//textarea", value, "Optional Shipping Information 1")

    def enter_optional_shipping_info_2(self, value):
        self._textarea("//label[contains(text(),'Optional Shipping Information 2')]/ancestor::igx-input-group//textarea", value, "Optional Shipping Information 2")

    def enter_shipper_agent_signature(self, value):
        self._enter_text("//label[contains(text(),'Signature of Shipper Agent')]/ancestor::igx-input-group//input", value, "Signature of Shipper Agent")

    # ====================================================================================================
    # ACCOUNTING INFORMATION (START)
    # ====================================================================================================

    def enter_unique_reference_number(self, value):
        self._enter_text("//label[contains(text(),'Reference')]/ancestor::igx-input-group//input", value, "Unique Reference Number")

    def enter_amount_of_insurance(self, value):
        self._enter_text("//label[contains(text(),'Insurance')]/ancestor::igx-input-group//input", value, "Amount Of Insurance")

    # ====================================================================================================
    # FLIGHT DETAILS (START)
    # ====================================================================================================

    def click_flight_button(self):
        self._click("//button[contains(text(),'Flight')]", "Flight Button")

    def enter_flight_number(self, value):
        self._enter_text("//label[contains(text(),'Flight Number')]/ancestor::igx-input-group//input", value, "Flight Number")

    def enter_flight_date(self, value):
        self._enter_text("//label[contains(text(),'Flight Date')]/ancestor::igx-input-group//input", value, "Flight Date")

    def enter_sta(self, value):
        self._enter_text("//label[contains(text(),'STA')]/ancestor::igx-input-group//input", value, "STA")

    def click_flight_details_save(self):
        self._click("//button[contains(text(),'SAVE') or contains(text(),'Save')]", "Flight Details SAVE button")

    # ====================================================================================================
    # RATE LINE (START)
    # ====================================================================================================

    def enter_nop(self, value):
        self._enter_text("//label[contains(text(),'NOP')]/ancestor::igx-input-group//input", value, "NOP")

    def click_dimension_link(self):
        self._click("//a[contains(text(),'Dimension')]", "Dimension Link")

    def enter_length(self, value):
        self._enter_text("//label[contains(text(),'Length')]/ancestor::igx-input-group//input", value, "Length")

    def enter_width(self, value):
        self._enter_text("//label[contains(text(),'Width')]/ancestor::igx-input-group//input", value, "Width")

    def enter_height(self, value):
        self._enter_text("//label[contains(text(),'Height')]/ancestor::igx-input-group//input", value, "Height")

    def click_cargo_info_save(self):
        self._click("//button[contains(text(),'SAVE') or contains(text(),'Save')]", "Cargo Information SAVE button")

    def enter_gross_weight(self, value):
        self._enter_text("//label[contains(text(),'Gross Weight')]/ancestor::igx-input-group//input", value, "Gross Weight")

    def enter_commodity_item_no(self, value):
        self._enter_text("//label[contains(text(),'Commodity Item No')]/ancestor::igx-input-group//input", value, "Commodity Item Number")

    def select_shc_dropdown(self, value):
        self._dropdown_select("//label[contains(text(),'SHC')]/ancestor::igx-input-group//input", value, "SHC Dropdown")

    def enter_rate_charge(self, value):
        self._enter_text("//label[contains(text(),'Rate Charge')]/ancestor::igx-input-group//input", value, "Rate Charge")

    def enter_nature_of_goods(self, value):
        self._textarea("//label[contains(text(),'Nature of Goods')]/ancestor::igx-input-group//textarea", value, "Nature of Goods")

    def click_cargo_details_save_changes(self):
        self._click("//button[contains(text(),'SAVE CHANGES')]", "Cargo Details SAVE CHANGES button")

    # ====================================================================================================
    # FINAL ACTIONS (START)
    # ====================================================================================================

    def click_aci_save(self):
        self._click("//button[contains(text(),'SAVE') or contains(text(),'Save')]", "ACI SAVE button")

    def click_aci_submit(self):
        self._click("//button[contains(text(),'SUBMIT') or contains(text(),'Submit')]", "ACI SUBMIT button")
