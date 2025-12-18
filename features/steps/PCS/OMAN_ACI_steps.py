from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium import webdriver
# from pages.Actions.PCS.Shared_page import SharedPage
from pages.Actions.OMAN.OMAN_ACI_page import ACIPage
from pages.Actions.OMAN.OMAN_page import OMANPage
from pages.Actions.OMAN.OMAN_page import ExportLocators
from pages.Actions.OMAN.OMAN_page import ExportPage
from pages.Actions.BOGOTA.bogota_page import bogotaPage
from pages.Locators.PCS.Locators import Locators
from pages.Locators.OMAN.OMAN_Locators import Locators
from utils.browser_setup import BrowserSetup
from utils.excel_reader import excel
from utils.excel_reader import read_excel_with_filter  # ✅ correct
# from utils.excel_reader import read_excel_data as read_excel_with_filter
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from datetime import datetime
from behave import use_step_matcher
import json
import time
import allure
today_date = datetime.today().strftime('%d/%m/%Y')  # adjust format if needed



# ====================================================================================================

use_step_matcher("re")


# -------------------- Export ACI --------------------
@when("Click on Export ACI link")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_export_aci_link()

@when("Enter ACI Prefix")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_prefix()

@when("Enter ACI AWB number")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_awb_number()

@when("Enter ACI Destination")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_destination()

@when("Enter ACI Pieces")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_pieces()

@when("Enter ACI Weight")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_weight()

@when("Enter ACI SHC")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_shc()

@when("Enter ACI Commodity")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_commodity()

@when("Enter ACI HSCC")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_aci_hscc()

@when("Enter Cargo Description")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_cargo_description()

# -------------------- Shipper Details --------------------
@when("Enter Shipper Code")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_shipper_code()

@when("Select Shipper Name from dropdown Combo")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.select_shipper_name()

@when("Enter Place")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_place()

@when("Enter Street Address 1")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_street_address_1()

@when("Enter Address 2")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_address_2()

@when("Enter Address Area")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_address_area()

@when("Enter Phone")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_phone()

@when("Enter Email")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_email()

@when("Enter Fax Number")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_fax_number()

@when("Enter Account Number")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_account_number()

@when("Enter Pin Code")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_pin_code()

@when("Enter Address Block")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_address_block()

@when("Enter Other City Code")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_other_city_code()

# -------------------- Consignee Details --------------------
@when("Enter Consignee Code")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_consignee_code()

@when("Select Consignee Name from dropdown Combo")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.select_consignee_name()

@when("Enter Street Address 2")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_consignee_street_address_2()

# -------------------- Notify Party --------------------
@when("Select Same As Consignee check box")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.select_same_as_consignee()

# -------------------- Origin Agent Details --------------------
@when("Enter Agent Name")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_agent_name()

@when("Enter Agent Account Number")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_agent_account_number()

@when("Enter Agent IATA Code")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_agent_iata_code()

@when("Enter CASS Code")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_cass_code()

@when("Enter Agent Participant Id")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_agent_participant_id()

@when("Select Agent's City from dropdown Combo")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.select_agent_city()

# -------------------- Other Details --------------------
@when("Enter Place of Execution")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_place_of_execution()

@when("Enter Digital Signature")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_digital_signature()

@when("Enter Handling Information")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_handling_information()

@when("Enter Special Service Request")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_special_service_request()

@when("Enter Optional Shipping Information 1")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_optional_shipping_info_1()

@when("Enter Optional Shipping Information 2")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_optional_shipping_info_2()

@when("Enter Signature of Shipper Agent")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_signature_shipper_agent()

# -------------------- Accounting Information --------------------
@when("Enter unique Reference number")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_unique_reference_number()

@when("Enter Amount of Insurance")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_amount_of_insurance()

# -------------------- Flight --------------------
@when("Click on Flight button")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_flight_button()

@when("Enter Flight Number")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_flight_number()

@when("Enter Flight Date")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_flight_date()

@when("Enter STA")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_sta()

@when("Click on Flight Details SAVE button")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_flight_details_save()

# -------------------- Rate Line --------------------
@when("Enter NOP")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_nop()

@when("Click on Dimension Link")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_dimension_link()

@when("Enter Length")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_length()

@when("Enter Width")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_width()

@when("Enter Height")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_height()

@when("Click on Cargo Information SAVE button")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_cargo_info_save()

@when("Enter Gross Weight")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_gross_weight()

@when("Enter Commodity Item No")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_commodity_item_no()

@when("Select SHC from dropdown Combo")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.select_shc_dropdown()

@when("Enter Rate Charge")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_rate_charge()

@when("Enter Nature of Goods")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.enter_nature_of_goods()

@when("Click on Cargo Details SAVE CHANGES button")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_cargo_details_save_changes()

@when("Click on ACI SAVE button")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_aci_save()

@when("Click on ACI SUBMIT button")
def step_impl(context):
    context.page = ACIPage(context.driver)
    context.page.click_aci_submit()
