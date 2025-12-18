from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.Actions.BOGOTA.bogota_page import bogotaPage
from pages.Actions.PCS.Shared_page import SharedPage
from utils.browser_setup import BrowserSetup
from selenium import webdriver
from datetime import datetime


@given('I launch the BOGOTA browser')
def step_launch_browser(context):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.bogota = bogotaPage(context.driver)


@when("I open the BOGOTA login page")
def step_impl(context):
    context.page = bogotaPage(context.driver)
    context.page.open()

@when('I should see the "Sign in to your account" title')
def step_impl(context):
    assert context.page.is_sign_in_title_displayed(), "Sign in title was not displayed"

@when("I enter valid username and password")
def step_impl(context):
    context.page.OMAN_enter_credentials("bogadminuat@yopmail.com", "Kale_123")

@when("I click the BOGOTA login button")
def step_impl(context):
    context.page = SharedPage(context.driver)
    context.page.click_OMAN_login()

# @then("I should see the BOGOTA dashboard page")
# def step_impl(context):
#     assert context.page.is_dashboard_displayed()
#     context.driver.quit()

@then("I should see the HOME title")
def step_impl(context):
    context.page = bogotaPage(context.driver)
    assert context.page.is_home_title_visible(), "HOME title is not visible on the page"
    print("DEBUG URL:", context.driver.current_url)
    print("DEBUG TITLE:", context.driver.title)
    context.driver.save_screenshot("debug_after_login.png")
    print("Screenshot taken: debug_after_login.png")


# @when("I should see the BOGOTA dashboard page")
# def step_impl(context):
#     assert context.page.is_dashboard_displayed()
#     context.driver.quit()

# @then('I hover over the BOGOTA sidebar to expand it')
# def step_impl(context):
#     context.page.expand_sidebar()

@then('I should be able to search for "Export"')
def step_impl(context):
    context.page.search_for_export()

# @when('I hover over the sidebar to expand it')
# def step_impl(context):
#     context.page.expand_sidebar()


@then('I click on the "Job Maintenance" option')
def step_impl(context):
    context.page.click_job_maintenance()

@then('I should see the JOB MANAGEMENT label on screen')
def step_wait_for_job_management_label(context):
    context.bogota.wait_for_job_management_label()

@then('I click the "+" button to add a new job')
def step_impl(context):
    context.bogota = bogotaPage(context.driver)
    context.bogota.click_add_new_job()

@then('QUICK AWB button should be visible')
def step_quick_awb_visible(context):
    assert context.bogota.is_quick_awb_visible(), "QUICK AWB button not visible"

@then('I click on QUICK AWB link')
def step_click_quick_awb(context):
    context.bogota = bogotaPage(context.driver)
    context.bogota.click_quick_awb()

@then('I select "DIRECT" as Shipment Type')
def step_click_shipment_type_and_select_direct(context):
    context.bogota.click_shipment_type_and_select_direct()

@then('I enter "{value}" in the Prefix field')
def step_enter_prefix(context, value):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_prefix(value)

# @then('I enter 157 in the Prefix field')
# def step_enter_prefix(context):
#     value = "127"
#     context.bogota.enter_prefix(value)    

@then('I enter AWB No in the MAWB No. field')
def step_enter_mawb_number(context):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_mawb_number()

@then('I select "{dest_code}" in the Destination dropdown')
def step_select_destination(context, dest_code):
    context.bogota = bogotaPage(context.driver)
    context.bogota.select_destination(dest_code)

@then('I select "{org_code}" in the Origin dropdown')
def step_select_destination(context, org_code):
    context.bogota = bogotaPage(context.driver)
    context.bogota.select_origin(org_code)

@then('I enter "{number}" in the NoP field')
def step_enter_number_of_pieces(context, number):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_number_of_pieces(number)

@then('I enter "{number}" in the Gr Wt field')
def step_enter_weight(context, number):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_weight(number) 

@then('I enter "{fltNo}" in the fltNo field')
def step_enter_fltNo(context, fltNo):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_fltNo(fltNo)     

@then('I enter Flight Code as "{code}"')
def step_enter_flt_code(context, code):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_flt_code(code)

# CALENDAR DATE ===========================================================================
@then('I enter Flt date in the Flt date field')
def step_enter_flt_date(context):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_flt_date()
# CALENDAR DATE ===========================================================================    

@then('I enter "{text}" in the Nature of Goods field')
def step_enter_nature_of_goods(context, text):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_nature_of_goods(text)

@then('I enter "{commodity}" in the Commodity field')
def step_enter_commodity(context, commodity):
    context.bogota = bogotaPage(context.driver)
    context.bogota.enter_commodity(commodity)

# @then('I select "ACT - Active Temperature Controlled System" from the SHC dropdown')
# def step_select_shc_option(context):
#     bogota_page = bogotaPage(context.driver)
#     bogota_page.select_shc_option()

@then('I select "PERISHABLE" from the SHC dropdown')
def step_select_shc_option(context):
    bogota_page = bogotaPage(context.driver)
    bogota_page.select_shc_option()   

@then('I select Handling Location as "TAESCOL_TC1 - TAESCOL_TC1"')
def step_impl(context):
    page = bogotaPage(context.driver)
    page.select_handling_location()

@then('I enter GHA as "{gha_text}"')
def step_impl(context, gha_text):
    page = context.page
    page.enter_gha(gha_text)    

@then('I click the ADD DIMENSION button')
def step_click_add_dimension(context):
    context.bogota.click_add_dimension()

@then('I wait for the Cargo Information popup to appear')
def step_wait_for_cargo_info_popup(context):
    context.bogota.wait_for_cargo_info_popup()

@then('I enter "{value}" in the Pieces field')
def step_enter_pieces(context, value):
    context.bogota.enter_pieces(value)

@then('I enter "{value}" in the Length field')
def step_enter_length(context, value):
    context.bogota.enter_length(value)

@then('I enter "{value}" in the Width field')
def step_enter_width(context, value):
    context.bogota.enter_width(value)

@then('I enter "{value}" in the Height field')
def step_enter_height(context, value):
    context.bogota.enter_height(value)
    context.bogota.select_uom_cm()

@then('I verify that the Total Volumetric WT is "{expected_wt}"')
def step_verify_total_volumetric_wt(context, expected_wt):
    actual_wt = context.bogota.get_total_volumetric_wt()
    assert actual_wt == expected_wt, f"Expected Total Volumetric WT to be {expected_wt}, but got {actual_wt}"

@then('I click the Popup Save button')
def step_click_popup_save(context):
    context.bogota.click_popup_save()

@then('I wait for the Cargo Information popup to close')
def step_wait_create_quick_awb(context):
    context.bogota.wait_for_create_quick_awb()

@when('I click on Save button and wait for success popup')
def step_click_save_and_wait(context):
    context.bogota.click_save_and_wait_for_success()









