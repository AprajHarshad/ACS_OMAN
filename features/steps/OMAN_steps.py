from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium import webdriver
# from pages.Actions.PCS.Shared_page import SharedPage
from pages.Actions.OMAN.OMAN_page import OMANPage
from pages.Actions.OMAN.OMAN_page import ExportLocators
from pages.Actions.OMAN.OMAN_page import ExportPage
from pages.Actions.OMAN.OMAN_page import ExportACIPage
from pages.Actions.BOGOTA.bogota_page import bogotaPage
from pages.Locators.PCS.Locators import Locators
from pages.Locators.OMAN.OMAN_Locators import Locators
from utils.browser_setup import BrowserSetup
from utils.excel_reader import excel
from utils.excel_reader import read_excel_with_filter  # ✅ correct
# from utils.excel_reader import read_excel_data as read_excel_with_filter
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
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

@given("I launch the OMAN browser")
def step_impl(context):
    context.driver = BrowserSetup().get_driver()
    context.page = OMANPage(context.driver)

@when("I open the OMAN login page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.open()    


#  ----------------------------------------- OMAN  STAKEHOLDERS START -----------------------------------------

@when("I enter valid OMAN Admin username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("mctoman@yopmail.com", "Kale@123")  

@when("I enter valid OMAN Freight Forwarder username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("novelmuscut", "Kale@123")

@when("I enter valid OMAN Airline username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("salamairline", "Kale@123")  

@when("I enter valid OMAN GHA username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("omansats", "Kale@123")  

@when("I enter valid OMAN TPS username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("tpsmct", "Kale@123")  

@when("I enter valid OMAN Airport username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("mctairport", "Kale@123")  

@when("I enter valid OMAN Airline 2 username and password")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.OMAN_enter_credentials("AIRLINETURKOMAN", "Kale@123")  

#  ----------------------------------------- OMAN  STAKEHOLDERS END -----------------------------------------

# OMAN (LOGIN)
@when("I click the OMAN SignIn button")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.click_OMAN_login()      
    # time.sleep(10)

# OMAN-Dashboard (START)

@when("I should see the OMAN HOME page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.is_OMAN_dashboard_displayed()   

@when("Ad-hoc Requests label should be displayed")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.is_adhoc_requests_label_displayed(), "Ad-hoc requests label not displayed"

@when("I click the OMAN 1Y button")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.click_1Y() 

@when("Click on Dashboard page feature")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.click_Dashboard_feature()   

@when('I hover over the OMAN sidebar to expand it')
def step_impl(context):
    # context.page.LCCT_expand_sidebar()      
    landing_page = OMANPage(context.driver)
    landing_page.LCCT_expand_sidebar()       

@when('I search for Job Maintenance in the sidebar')
def step_impl(context):
    search_text = "Job Maintenance"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text)  

@when('I search for Slot Dock Summary in the sidebar')
def step_impl(context):
    search_text = "Slot Dock Summary"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text)

@when('I search for Booking Request in the sidebar')
def step_impl(context):
    search_text = "Booking Request"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text)     
 
@when('I search for Yard Check In in the sidebar')
def step_impl(context):
    search_text = "Yard Check In"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text)    

@when('I search for Messaging Tracker In in the sidebar')
def step_impl(context):
    search_text = "Messaging Tracker"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text) 


# Navigate to Export Job
@when("I click on Export Job Maintenance")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.exports_job_maintenance()

# Navigate to Messaging Tracker
@when("I click on Messaging Tracker")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.messaging_tracker()

@when("I should see the Export Job List label")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Export_Job_List_Label()

@when("I should see Export Jobs Details page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Export_Job_Details_Label()    

# check this
@when("Click on Export New Job button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_new_job()
    time.sleep(5)

# check this 
@when("Click on Export JOB DETAILS - FULL DATA CAPTURE")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_full_data_capture()

@when("Check for the Create Export Job page header")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_create_export_job_header()
# check this
# OMAN-Dashboard (END)

# Import 
@when("I click on Import Job Maintenance")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.imports_job_maintenance()

@when("I should see the Import Job List label")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Imports_Job_List_Label()

@when("I should see the Messaging Tracker label")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Messaging_Tracker_Label()

# Import 

# Common START
# @when("I click on New Job button")
# def step_impl(context):
#     context.page.click_oman_new_job_button()

@when("I click on QUICK AWB link")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_oman_quick_awb()    

@then("I should see the Create Quick AWB page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Create_Quick_AWB_Label()

# Stocks
@when('I search for Stocks in the sidebar')
def step_impl(context):
    search_text = "Stocks"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text) 

@when("I click on Stocks and navigate to Stock Management")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.search_stocks()

@when("I should see Available Stock page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Available_Stock_Label()   

@when("I click on Create Document button on Available Stock page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.oman_create_stock()   

@when("I should see the Create Stock page")
def step_impl(context):
    context.page = OMANPage(context.driver)
    assert context.page.check_Create_Stock_Label()      

# =======================================  Quick AWB START ================================================


# @then('I enter "157" in the Prefix field')
# def step_enter_prefix(context, value):
#     value = '157'
#     context.page = OMANPage(context.driver)
#     context.page.enter_prefix(value)

# # @then('I enter 157 in the Prefix field')
# # def step_enter_prefix(context):
# #     value = "127"
# #     context.page.enter_prefix(value)    

# @then('I enter OMAN AWB No in the MAWB No. field')
# def step_enter_mawb_number(context):
#     context.page = OMANPage(context.driver)
#     context.page.enter_mawb_number()

# @then('I select "SHIVAJI" in the Destination dropdown')
# def step_select_destination(context, dest_code):
#     dest_code = 'SHIVAJI'
#     context.page = OMANPage(context.driver)
#     context.page.select_destination(dest_code)

# @then('I enter "10" in the NoP field')
# def step_enter_number_of_pieces(context, number):
#     number = '10'
#     context.page = OMANPage(context.driver)
#     context.page.enter_number_of_pieces(number)

# @then('I enter "100" in the Gr Wt field')
# def step_enter_weight(context, number):
#     number = '100'
#     context.page = OMANPage(context.driver)
#     context.page.enter_weight(number) 

# @then('I enter "1122" in the fltNo field')
# def step_enter_fltNo(context, fltNo):
#     fltNo = '1122'
#     context.page = OMANPage(context.driver)
#     context.page.enter_fltNo(fltNo)     

# # @then('I enter Flight Code as "{code}"')
# # def step_enter_flt_code(context, code):
# #     context.page = ExportPage(context.driver)
# #     context.page.enter_flt_code(code)

# # CALENDAR DATE ===========================================================================
# @then('I enter OMAN Flt date in the Flt date field')
# def step_enter_flt_date(context):
#     context.page = OMANPage(context.driver)
#     context.page.enter_flt_date()
# # CALENDAR DATE ===========================================================================    

# @then('I enter "PERISHABLE" in the Nature of Goods field')
# def step_enter_nature_of_goods(context, text):
#     text = 'PERISHABLE'
#     context.page = OMANPage(context.driver)
#     context.page.enter_nature_of_goods(text)

# @then('I enter "PERISHABLE" in the Commodity field')
# def step_enter_commodity(context, commodity):
#     commodity = 'PERISHABLE'
#     context.page = bogotaPage(context.driver)
#     context.page.enter_commodity(commodity)

# # @then('I select "ACT - Active Temperature Controlled System" from the SHC dropdown')
# # def step_select_shc_option(context):
# #     bogota_page = bogotaPage(context.driver)
# #     bogota_page.select_shc_option()

# @then('I select "PERISHABLE" from the OMAN SHC dropdown')
# def step_select_shc_option(context):
#     bogota_page = bogotaPage(context.driver)
#     bogota_page.select_shc_option()   

# @then('I select Handling Location as "TAESCOL_TC1 - TAESCOL_TC1"')
# def step_impl(context):
#     page = bogotaPage(context.driver)
#     page.select_handling_location()

# @then('I enter GHA as "{gha_text}"')
# def step_impl(context, gha_text):
#     page = context.page
#     page.enter_gha(gha_text)    

# @then('I click the ADD DIMENSION button')
# def step_click_add_dimension(context):
#     context.bogota.click_add_dimension()

# @then('I wait for the Cargo Information popup to appear')
# def step_wait_for_cargo_info_popup(context):
#     context.bogota.wait_for_cargo_info_popup()

# =======================================  Quick AWB END ================================================


@when("I click on Create Quick AWB SAVE button")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.oman_quick_AWB_save()

@when("I click on RESET button for Oman Export Quick AWB")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.oman_quick_AWB_RESET()

@when("I click on YES button for RESET confirmation")
def step_impl(context):
    context.page = OMANPage(context.driver)
    context.page.oman_quick_AWB_RESET_YES()


@then("GHA field should not be populated")
def step_impl(context):
    time.sleep(10)
    context.page = OMANPage(context.driver)
    assert not context.page.is_gha_populated(), \
        "❌ GHA field is populated but should be empty"


# Common END    

# Shipment

@when("Select required Export Shipper")
def step_impl(context):
    context.page = ExportPage(context.driver)
    shipper_name = 'EXPORT SHIPPER FROM MUSCAT'
    context.page.select_export_shipper(shipper_name)

@when("Select required Export Consignee")
def step_impl(context):
    context.page = ExportPage(context.driver)
    consignee_name = 'AIR CONSIGNEE'
    context.page.select_export_consignee(consignee_name)

@when("Enter Export Reference Number")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_reference()

@when("Select Export Shipment Date")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.select_export_shipment_date()

@when("Select Export Shipment Time")
def step_impl(context):
    context.page = ExportPage(context.driver)
    time_str = '23:23'
    context.page.select_export_shipment_time(time_str)

@when("Select Export Destination Airports")
def step_impl(context):
    context.page = ExportPage(context.driver)
    DEST = 'VIRGINIA'
    context.page.select_export_destination_airport(DEST)

# Cargo

@when("Enter Export Total pieces")
def step_impl(context):
    context.page = ExportPage(context.driver)
    pieces = '100'
    context.page.enter_export_total_pieces(pieces)

@when("Enter Export Gross Weight")
def step_impl(context):
    context.page = ExportPage(context.driver)
    weight = '1000'
    context.page.enter_export_gross_weight(weight)

@when("Enter Export Total Volume")
def step_impl(context):
    context.page = ExportPage(context.driver)
    volume = '1000'
    context.page.enter_export_total_volume(volume)

@when("Enter Export SHC")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_shc()

@when("Enter Export Commodity")
def step_impl(context):
    context.page = ExportPage(context.driver)
    Commodity = 'GEN'
    context.page.enter_export_commodity(Commodity)

@when("Enter Export Nature of Goods")
def step_impl(context):
    context.page = ExportPage(context.driver)
    Nature_of_Goods = 'GENERAL'
    context.page.enter_export_nature_of_goods(Nature_of_Goods)

@when("Click on Export SAVE JOB")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_save_job()

@when("I select From Date as Today's date")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_from_date()   

# E-Docket

@when("Click on Export E-Docket Upload file button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.export_edocket_upload_file()

@when("Verify the message")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_edocket_message()

@when("Click on Export E-Docket SUBMIT button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.export_edocket_submit()

# Assign AWB

@when("Click on Edit button on Export Job List")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_edit_on_job_list()

@when("Click on Export ASSIGN AWB button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_assign_awb()

@when("Select the required Airline for Export")
def step_impl(context):
    context.page = ExportPage(context.driver)

@when("Enter the MAWB number")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_mawb()

@when("Click on Export Assign AWB SAVE button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_awb_save()

@when("Check the Completed Job Details status")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_completed_job_status()


# Ad hoc Rates

@when("Click on Export + Ad hoc Rate")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_adhoc_rate()

@when("Enter Export Freight Rate as 1")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_freight_rate()

@when("Select Export Product Code")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.select_export_product_code()

@when("Enter Export Remarks")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_remarks()

@when("Click on Export Ad hoc Rate SEND")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_adhoc_send()


# Book Export Flight

@when("Click on Export Flights tab")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_flights_tab()

@when("Click on Export MANUAL BOOKING button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_manual_booking()

@when("Enter Export Airline No")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_flight_no()

# CALENDAR DATE ===========================================================================
@when("I enter Flight date for Booking flight")
def step_enter_flt_date(context):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_flt_date()
# CALENDAR DATE =========================================================================== 

@when("Select Export Space Allocation Code")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.select_export_space_allocation_code()

@when("Select Export Airline Date")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.select_export_flight_date()

@when("Select Export Airline Time")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.select_export_flight_time()

@when("Click on SEND BOOKING REQUEST")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_send_booking_request()

@when("Click on YES button on Confirmation popup")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_booking_confirm_yes()


# Export Airline login

# @when("Enter Username and Password for Export Airline login")
# def step_impl(context):
#     context.page = ExportPage(context.driver)
#     context.page.enter_export_airline_credentials()

# @when("Click on Sign In for Export Airline")
# def step_impl(context):
#     context.page = ExportPage(context.driver)
#     context.page.click_export_airline_signin()

@when("Search for Ad hoc Rate")
def step_impl(context):
    search_text = "Adhoc"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text)  

@when("Check for the Ad hoc Rate Requests page header")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_adhoc_rate_header()

@when("Click on eye icon of first entry in Ad hoc Rate table")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_first_adhoc_rate_eye()

@when("Click on Export ACCEPT RATE")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_accept_rate()

@when("Search for Booking Request")
def step_impl(context):
    search_text = "Booking Request"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text)  

@when("Check for the Freight Booking Request page header")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_booking_request_header()

@when("Click on eye icon of first entry in Freight Booking table")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_first_booking_request_eye()

@when("Click on Export CONFIRM BOOKING button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_confirm_booking()


# Book GHA

@when("Check the Export BOOKING CONFIRMED status")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_booking_confirmed()

@when("Click on Export Submit To GHA arrow")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_submit_to_gha()


# Book Slot

@when("Click on Export eye icon of first entry in Master Jobs table")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_first_master_job_eye()

@when("Click on Export GENERATE TOKEN button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_generate_token()

@when("Check the Export Book Slot page header")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_book_slot_header()

@when("Select the Export 1-hour time slot")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.select_export_time_slot()

@when("Enter the Export Vehicle No")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_vehicle_no()

@when("Enter the Export Driver Name")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_driver_name()

@when("Enter the Export Driver Mob No")
def step_impl(context):
    context.page.enter_export_driver_mob()

@when("Enter the Export Driver License")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.enter_export_driver_license()

@when("Click on SAVE button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_book_slot_save()


# Yard Check in

# @when("Enter Username and Password for Export TPS login")
# def step_impl(context):
#     context.page = ExportPage(context.driver)
#     context.page.enter_export_tps_credentials()

# @when("Click on Sign In for Export TPS")
# def step_impl(context):
#     context.page = ExportPage(context.driver)
#     context.page.click_export_tps_signin()

@when("Search for Yard Check In")
def step_impl(context):
    search_text = "Yard Check In"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text) 

@when("Check the Export YARD CHECK IN page header")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_yard_checkin_header()

@when("Click on Arrow icon of first entry in Export YARD CHECK IN table")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_yard_checkin_first_entry()

# GHA Login

# @when("Enter Username and Password for Export GHA login")
# def step_impl(context):
#     context.page = ExportPage(context.driver)
#     context.page.enter_export_gha_credentials()

# @when("Click on Sign In for Export GHA")
# def step_impl(context):
#     context.page = ExportPage(context.driver)
#     context.page.click_export_gha_signin()

@when("Search for Slot Dock Summary")
def step_impl(context):
    search_text = "Slot Dock Summary"
    context.page = OMANPage(context.driver)
    context.page.enter_text_in_LCCT_sidebar_search(search_text) 

@when("Check the Export Slot Dock Summary page header")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_slot_dock_summary_header()

@when("Click on Eye icon of first entry in Export SLOT DOCK SUMMARY LIST table")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_slot_dock_summary_eye()

@when("Click on Export DOCK IN button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_dock_in()

@when("Click on Export Action button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_action_button()

@when("Click on SUBMIT button on Export Manual Warehouse Acceptance popup")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_warehouse_accept_submit()

@when("Click on Export DOCK OUT button")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.click_export_dock_out()

@then("Check the Export DOCK OUT status in Master Jobs table")
def step_impl(context):
    context.page = ExportPage(context.driver)
    context.page.verify_export_dock_out_status()


# ---- Add Dimension START ----
@when('I click on Add Dimension')
def step_click_add_dimension(context):
    context.page = ExportPage(context.driver)
    context.page.add_dimension()


@when('I enter Pieces')
def step_enter_pieces(context):
    context.page = ExportPage(context.driver)
    context.page.enter_pieces()


@when('I enter Length')
def step_enter_length(context):
    context.page = ExportPage(context.driver)
    context.page.enter_length()


@when('I enter Width')
def step_enter_width(context):
    context.page = ExportPage(context.driver)
    context.page.enter_width()


@when('I enter Height')
def step_enter_height(context):
    context.page = ExportPage(context.driver)
    context.page.enter_height()


@when('I click on Cargo Information Detail SAVE button')
def step_click_cargo_info_save(context):
    context.page = ExportPage(context.driver)
    context.page.click_save_cargo_information_detail()

# ---- Add Dimension END ----


# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX


# ACI 


@when("Click on Export ACI link")
def step_export_aci_link(context):
    context.page = ExportACIPage(context.driver)
    context.page.click_export_aci()


@when("Enter ACI Prefix")
def step_enter_aci_prefix(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_prefix()


@when("Enter ACI AWB number")
def step_enter_aci_awb(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_awb()


@when("Enter ACI Destination")
def step_enter_aci_destination(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_destination()


@when("Enter ACI Pieces")
def step_enter_aci_pieces(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_pieces()


@when("Enter ACI Weight")
def step_enter_aci_weight(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_weight()


@when("Enter ACI SHC")
def step_enter_aci_shc(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_shc()


@when("Enter ACI Commodity")
def step_enter_aci_commodity(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_commodity()


@when("Enter ACI HSCC")
def step_enter_aci_hscc(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_aci_hscc()


@when("Enter Cargo Description")
def step_enter_cargo_description(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_cargo_desc()



#############################
# SHIPPER
#############################

@when("Enter Shipper Code")
def step_enter_shipper_code(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_shipper_code()


@when("Select Shipper Name from dropdown Combo")
def step_select_shipper_name(context):
    context.page = ExportACIPage(context.driver)
    context.page.select_shipper_name()


@when("Enter Place")
def step_enter_place(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_place()


@when("Enter Street Address 1")
def step_enter_street1(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_street_address_1()


@when("Enter Address 2")
def step_enter_address2(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_address_2()


@when("Enter Address Area")
def step_enter_area(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_address_area()


@when("Enter Phone")
def step_enter_phone(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_phone()


@when("Enter Email")
def step_enter_email(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_email()


@when("Enter Fax Number")
def step_enter_fax(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_fax()


@when("Enter Account Number")
def step_enter_account(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_account()


@when("Enter Pin Code")
def step_enter_pin(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_pin_code()


@when("Enter Address Block")
def step_enter_block(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_address_block()


@when("Enter Other City Code")
def step_enter_other_city(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_other_city()


@when("Enter Consignee Code")
def step_enter_consignee_code(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_consignee_code()


@when("Select Consignee Name from dropdown Combo")
def step_select_consignee_name(context):
    context.page = ExportACIPage(context.driver)
    context.page.select_consignee_name()


@when("Enter Street Address 2")
def step_street2(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_consignee_street_2()


@when("Select Same As Consignee check box")
def step_same_as_consignee(context):
    context.page = ExportACIPage(context.driver)
    context.page.check_same_as_consignee()


@when("Enter Agent Name")
def step_agent_name(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_agent_name()


@when("Select Agent's City from dropdown Combo")
def step_agent_city(context):
    context.page = ExportACIPage(context.driver)
    context.page.select_agent_city()


@when("Enter Place of Execution")
def step_enter_execution(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_place_execution()


@when("Enter Digital Signature")
def step_enter_signature(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_digital_signature()


@when("Click on Flight button")
def step_click_flight(context):
    context.page = ExportACIPage(context.driver)
    context.page.click_flight()



@when("Enter NOP")
def step_nop(context):
    context.page = ExportACIPage(context.driver)
    context.page.enter_nop()


@when("Click on ACI SAVE button")
def step_aci_save(context):
    context.page = ExportACIPage(context.driver)
    context.page.click_aci_save()


@when("Click on ACI SUBMIT button")
def step_aci_submit(context):
    context.page = ExportACIPage(context.driver)
    context.page.click_aci_submit()




# ----------------------------
# Behave Step Definitions
# ----------------------------



# NOTE: Place these step defs into features/steps/export_steps.py

@given('I open Export Create Job page')
def step_open_create_export_job(context):
    page = ExportPage(context.driver, context)
    page.click_export_new_job()
    page.click_export_job_details_full()
    page.check_create_export_job_header()

@when('I click on Export SAVE JOB')
def step_click_save_job(context):
    ExportPage(context.driver, context).click_export_save_job()

# E-Docket
# @when('I upload E-Docket file "{file_path}"')
# def step_upload_e_docket(context, file_path):
#     ExportPage(context.driver, context).click_e_docket_upload(file_path)

# @when('I submit the E-Docket and verify message "{msg}"')
# def step_submit_e_docket(context, msg):
#     ExportPage(context.driver, context).e_docket_submit_and_verify(msg)

# Assign AWB
# @when('I click Edit on Export Job List')
# def step_click_edit(context):
#     ExportPage(context.driver, context).click_edit_on_job_list()



# @when('I select Airline "{airline}" and enter MAWB "{mawb}"')
# def step_select_airline_mawb(context, airline, mawb):
#     ExportPage(context.driver, context).select_airline_and_enter_mawb(airline, mawb)



# Ad hoc Rates
# @when('I click on Export Ad hoc Rate')
# def step_click_add_adhoc(context):
#     ExportPage(context.driver, context).click_add_adhoc_rate()

# @when('I enter Export Freight Rate "{rate}" product "{product}" remarks "{remarks}" and send')
# def step_send_adhoc(context, rate, product, remarks):
#     ExportPage(context.driver, context).enter_freight_rate_and_send(rate, product, remarks)

# Book Export Flight
# @when('I book manual flight airline "{airline}" destination "{dest}" date "{date}" time "{time}"')
# def step_book_manual_flight(context, airline, dest, date, time):
#     ExportPage(context.driver, context).open_flights_tab_and_manual_booking()
#     ExportPage(context.driver, context).fill_manual_booking(airline, dest, date, time)

# Book GHA
# @when('I submit job to GHA')
# def step_submit_to_gha(context):
#     ExportPage(context.driver, context).submit_to_gha()

# Book Slot
# @when('I generate token and book slot with vehicle "{vehicle}" driver "{driver}" mobile "{mobile}" license "{license}"')
# def step_book_slot(context, vehicle, driver, mobile, license):
#     ExportPage(context.driver, context).click_master_job_first_eye_and_generate_token()
#     ExportPage(context.driver, context).check_book_slot_header()
#     ExportPage(context.driver, context).select_1hour_slot_and_fill_driver(vehicle, driver, mobile, license)

# Yard Check in
# @when('I login to TPS "{username}" "{password}" and open yard checkin')
# def step_tps_yard(context, username, password):
#     ExportPage(context.driver, context).tps_login_and_search_yard_checkin(username, password)
#     ExportPage(context.driver, context).check_yard_checkin_header()
#     ExportPage(context.driver, context).click_yard_first_row_arrow()

# GHA Login and Dock In/Out
# @when('I login to GHA "{username}" "{password}" and perform dock workflow')
# def step_gha_dock(context, username, password):
#     ExportPage(context.driver, context).gha_login(username, password)
#     ExportPage(context.driver, context).check_slot_dock_header()
#     ExportPage(context.driver, context).open_first_slot_dock_and_dock_in()
#     ExportPage(context.driver, context).check_dock_out_status_in_master_jobs()

# Generic verifications
# @then('I should see a notification containing "{msg}"')
# def step_verify_toast(context, msg):
#     text = ExportPage(context.driver, context).wait_for_toast_and_get_text()
#     assert msg in text, f"Expected '{msg}' in toast '{text}'"
#     print(f"✅ Verified toast contains: {msg}")


