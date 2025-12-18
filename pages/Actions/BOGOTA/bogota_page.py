from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
from pages.Locators.OMAN.OMAN_Locators import Locators
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from datetime import datetime
import time
import random



class bogotaPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20) 
        self.url = "https://cesuat.kalelogistics.com/login"
        self.sign_in_title = (By.XPATH, "//h1/strong[text()='Sign in to your account']")
        self.username_input = (By.ID, "txtEmailId")
        self.password_input = (By.ID, "txtPasswordId")
        self.sign_in_button = (By.ID, "btnLoginId")
        self.home_title = (By.XPATH, "//*[contains(text(), 'HOME')]")
        self.search_input = (By.XPATH, "//input[@placeholder='Search']")
        self.sidebar_toggle = (By.CSS_SELECTOR, "div.sidebar-toggler-box")
        self.job_maintenance_link = (By.XPATH, "//a[span[text()='Job Maintenance']]")
        self.job_management_label = (By.XPATH, "//h2[contains(text(), 'JOB MANAGEMENT')]")
        self.add_new_job_button = (By.XPATH, "//button[contains(@class, 'plus')]")
        self.quick_awb_button = (By.XPATH, "//button[contains(text(), 'Quick AWB')]")
        self.quick_awb_label = (By.XPATH, "//span[text()='Create Quick AWB']")
        # Locator for the "Shipment Type" dropdown field
        self.shipment_type_dropdown = (By.XPATH, "//label[contains(text(), 'Shipment Type')]/following-sibling::div//input")

# Locators changed for OMAN (START)

        # Locator for the "DIRECT" option in the dropdown
        self.direct_option = (By.XPATH, "//div[@id='igx-drop-down-42-list']//div[text()='DIRECT']")
        # self.direct_option = (By.XPATH, "//span[normalize-space(text())='DIRECT']")

        # Locator for the "Prefix" field
        # self.prefix_input = (By.XPATH, "//label[normalize-space(text())='Prefix *']/following::input[1]")
        self.prefix_input = (By.XPATH, "//igx-input-group[.//label[contains(., 'Prefix')]]//input") 
        self.prefix_value = (By.XPATH, "//div[@role='listbox']//div[normalize-space(text())='{value}']")

        # Locator for the "MAWB No." field
        self.mawb_no_field = (By.XPATH, "//label[normalize-space(text())='MAWB No. *']/following::input[1]")  

        # Locator for the "Dest." field
        self.DEST_INPUT = (By.XPATH, "//igx-input-group[.//label[normalize-space(text())='Dest *']]//input")
        # self.destination_value = (By.XPATH, "//span[@title='DWB - Soalala ( Madagascar ) ']")

        # Locator for the "NoP" field
        self.nop = (By.XPATH, "//igx-input-group[.//label[contains(normalize-space(), 'NoP')]]")

        # Locator for the "Gr Wt" field
        self.grwt = (By.XPATH, "//input[@id='GrossWeightMAWB']")

        # Locator for the "fltCode" field
        self.fltCode = (By.ID, "AirlineCarrierCode")        

        # Locator for the "fltNo" field
        self.fltNo = (By.XPATH, "//igx-input-group[@class='igx-input-group igx-input-group--required igx-input-group--focused']//input[@id='AirlineCarrierCode']")

        # Locator for the "flt Date" field
        self.FLT_DATE_INPUT = (By.XPATH, "//div[@class='w-150 pr-2']//igx-icon[@title='Choose Date'][normalize-space()='calendar_today']")

        # Locator for the "Nature of Goods" field
        self.nature_of_goods_field = (By.XPATH, "(//input[@formcontrolname='CargoDescription'])[1]")     

        # Locator for the "Commodity" field
        self.commodity_field = (By.XPATH, "//input[@aria-expanded='true']")
              
        # Locator for the "SHC" field
        self.SHC_DROPDOWN = (By.XPATH, "//input[@name='comboInput' and @role='combobox']")
        self.SHC_OPTION_ACT = (By.XPATH, "//span[contains(text(),'ACT - Active Temperature Controlled System')]")

        # Locator for the "Handling Location" field
        self.handling_location_input = (By.XPATH, "//label[contains(text(), 'Handling Location')]/ancestor::igx-input-group//input")
        self.handling_location_option = (By.XPATH, "//div[@role='option' and contains(text(), 'TAESCOL_TC1 - TAESCOL_TC1')]")

        # Locator for the "GHA" field
        self.gha_input = (By.XPATH,"//label[contains(text(), 'GHA')]/following::input[@role='combobox'][1]")

        # Locator for the "ADD DIMENSION" link
        self.add_dimension_button = (By.XPATH, "//button[contains(text(), 'ADD DIMENSION')]")
    
        # Locator for the "Cargo Information (Detail)" Popup
        self.cargo_info_popup = (By.XPATH, "//h2[contains(text(),'Cargo Information (Detail)')]")

        # Locator for the "Pieces" field
        self.pieces_input = (By.XPATH, "//input[contains(@class,'cargo-info') and @type='text']")

        # Locator for the "Length" field
        self.length_input = (By.XPATH, "(//input[contains(@class,'cargo-info') and @type='text'])[2]")

        # Locator for the "Width" field
        self.width_input = (By.XPATH, "(//input[contains(@class,'cargo-info') and @type='text'])[3]")

        # Locator for the "Height" field
        self.height_input = (By.XPATH, "(//input[contains(@class,'cargo-info') and @type='text'])[4]")  

        self.UOM_CM_OPTION = (By.XPATH, "//igx-select-item//span[normalize-space()='CM']")

        # Locator for the "Tot Volumetric WT" field
        self.Tot_Volumetric_WT = (By.XPATH, "//input[@placeholder='Tot Volumetric WT']") 

        # Locator for the Save button & Popup window
        self.Popup_Save_Button = (By.XPATH, "//button[contains(@class, 'new-btn-primary mr-2') and normalize-space(text())='Save']")
        self.CREATE_QUICK_AWB_TEXT = (By.XPATH, "//span[contains(text(),'Create Quick AWB')]")
        self.dialog_popup = (By.XPATH, "//div[contains(@class, 'igx-dialog__window')]")  

        # Locator for AWB Save button & Popup message 
        self.SAVE_BUTTON = (By.XPATH, "//button[@class='new-btn-primary mr-2' and text()='Save']")
        self.SUCCESS_POPUP = (By.XPATH, "//div[contains(@class,'listview__process-alert') and contains(@class,'ng-green')]//p[contains(.,'Job saved successfully')]")  

    def open(self):
        self.driver.get(self.url)

    def is_sign_in_title_displayed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.sign_in_title)
            )
            return True
        except Exception as e:
            print(f"Sign in title not displayed: {e}")
            self.driver.save_screenshot("signin_title_error.png")
            return False    

    def enter_credentials(self, username, password):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username_input)
        ).send_keys("ALPHA")

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password_input)
        ).send_keys("Kale@123")    

    def click_login(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.sign_in_button)
        )
        button.click()

    def is_home_title_visible(self):
        return WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(self.home_title)
        ).is_displayed()

    def is_dashboard_displayed(self):
        try:
            WebDriverWait(self.driver, 30).until(
                EC.url_contains("LandingPage")
            )
            return True
        except:
            return False     


    def search_for_export(self):
        try:
            time.sleep(10)  # Consider replacing with wait for some dynamic element if possible
            search_input_elem = WebDriverWait(self.driver, 30).until(
                EC.visibility_of_element_located(self.search_input)
            )
            search_input_elem.clear()
            search_input_elem.send_keys("Export")
        except TimeoutException:
            print("Search input not found or not visible within timeout.")
            self.driver.save_screenshot("search_input_not_found.png")
            raise

    def expand_sidebar(self):
        try:
            time.sleep(20)
            sidebar_toggle = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located(self.sidebar_toggle)
            )
            actions = ActionChains(self.driver)
            actions.move_to_element(sidebar_toggle).pause(1).perform()
        except Exception as e:
            print(f"Error while expanding sidebar: {e}")            

    def click_job_maintenance(self):
        try:
            time.sleep(10)
            job_elem = WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable(self.job_maintenance_link)
            )
            job_elem.click()
            time.sleep(20)
        except Exception as e:
            print(f"Error clicking Job Maintenance: {e}")
            raise

    def wait_for_job_management_label(self):
        try:
            wait = WebDriverWait(self.driver, 20)
            print("Waiting for 'JOB MANAGEMENT' label to be visible...")
            wait.until(EC.visibility_of_element_located(self.job_management_label))
            print("'JOB MANAGEMENT' label is now visible.")
        except Exception as e:
            print(f"Error waiting for JOB MANAGEMENT label: {e}")
            self.driver.save_screenshot("job_management_error.png")
            raise 

    def click_add_new_job(self):
        try:
            # Wait for the "+" button to be visible and clickable
            button = WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable(self.add_new_job_button)
            )
            button.click()
            time.sleep(5)
            # if button.is_displayed():
            #     button.click()
            #     time.sleep(10)
            # else:
            #     raise Exception("Add New Job button is not visible.")
        except Exception as e:
            print(f"Error clicking '+' Add New Job button: {e}")
            self.driver.save_screenshot("add_new_job_error.png")
            raise   

    def click_quick_awb(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.quick_awb_button)
            ).click()
        time.sleep(10)

    def is_quick_awb_visible(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.quick_awb_button)
                )         
            return True
        except:
            return False
        
    def click_shipment_type_and_select_direct(self):
        print("Waiting for Shipment Type dropdown to be clickable...")
        dropdown = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.shipment_type_dropdown)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
        dropdown.click()

        print("Waiting for 'DIRECT' option to appear...")
        direct = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.direct_option)
        )
        direct.click()
       
    def enter_prefix(self, prefix_value):
        """Enter prefix value and click matching option from IgniteUI dropdown."""
        try:
            # Wait for input and scroll into view
            prefix_input = self.wait.until(
                EC.visibility_of_element_located(self.prefix_input)
            )
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", prefix_input
            )
            time.sleep(0.2)

            # Enter the value
            prefix_input.clear()
            prefix_input.send_keys(prefix_value)
            time.sleep(0.5)  # allow dropdown to populate

            # Dropdown option XPath
            option_xpath = f"/html[1]/body[1]/div[2]/div[1]/div[1]/div[1]/div[1]/igx-drop-down-item[1]/span[1]/span[1]/span[1]"

            # Wait for the option
            option = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, option_xpath))
            )

            # Try normal click → if intercepted, try JS
            try:
                option.click()
            except Exception:
                self.driver.execute_script("arguments[0].click();", option)

            print(f"✅ Selected Prefix: {prefix_value}")
            time.sleep(1)

        except TimeoutException:
            print(f"❌ Prefix value '{prefix_value}' not found in dropdown.")
                  

    def enter_mawb_number(self):
        def generate_awb_number():
            serial_number = random.randint(1000000, 9999999)
            check_digit = serial_number % 7
            return f"{serial_number}{check_digit}"

        awb_number = generate_awb_number()
        print(f"Generated Air Way Bill Number: {awb_number}")

        mawb_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.mawb_no_field)
        )
        mawb_field.send_keys(awb_number)
        


    def select_destination(self, dest_text="SHIVAJI"):
        """Enter destination code and pick matching dropdown option."""

        # 1. Click the DEST input field
        dest_input = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,
                "//label[normalize-space(text())='Dest *']/following::input[1]"
            ))
        )
        dest_input.clear()
        dest_input.send_keys(dest_text)
        time.sleep(3)
        # dest_input.send_keys(Keys.TAB)
        # 2. Wait for dropdown option & click it
        option = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,
                f"//span[@title='BOM - Chhatrapati Shivaji International Airport ( India ) ']"
            ))
        )
        option.click()

    def select_origin(self, org_text="SHIVAJI"):
        """Enter destination code and pick matching dropdown option."""

        # 1. Click the DEST input field
        org_input = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,
                "//label[normalize-space()='Org *']/following::input[@role='combobox'][1]"
            ))
        )
        org_input.clear()
        org_input.send_keys(org_text)
        time.sleep(3)
        # dest_input.send_keys(Keys.TAB)
        # 2. Wait for dropdown option & click it
        option = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,
                f"//span[@title='BOM - Chhatrapati Shivaji International Airport ( India ) ']"
            ))
        )
        option.click()     
        
    def enter_number_of_pieces(self, number):
            # Step 1: Click the field container to activate it
        nop_field_group = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(
            (By.XPATH, "//igx-input-group[.//label[contains(normalize-space(), 'NoP')]]")
        )
        )
        nop_field_group.click()

            # Step 2: Wait for the input to become visible
        input_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//igx-input-group[.//label[contains(normalize-space(), 'NoP')]]//input")
            )
        )

        # Step 3: Clear any existing text and enter your value
        input_field.clear()
        input_field.send_keys(number)    


    def enter_weight(self, number):
        weight_input = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.grwt)
        )
        weight_input.send_keys(number) 
        weight_input.send_keys(Keys.TAB)       

    def enter_flt_code(self, code):
        flt_code_field = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.fltCode)
        )
        flt_code_field.clear()
        flt_code_field.send_keys(code)
        print(f"Entered Flight Code: {code}")        

    def enter_fltNo(self, fltNo):
        """Enter value in the Flt. No. field."""
        flight_no_xpath = "//label[normalize-space(text())='Flt. No. *']/following::input[1]"

        field = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, flight_no_xpath))
        )

        field.clear()
        field.send_keys(fltNo)            
   

# NEW DATE METHOD (START)        

    def enter_flt_date(self):
        """Open the calendar and select today's date."""

        # 1. Click the calendar icon
        calendar_icon = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//igx-icon[@name='today']"))
        )
        calendar_icon.click()

        # 2. Click today's date (the cell marked with --current)
        today_date = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//igx-day-item[contains(@class,'igx-days-view__date--current')]//span")
            )
        )
        today_date.click()

# NEW DATE METHOD (END) 

    def enter_nature_of_goods(self, goods_text):
        wait = WebDriverWait(self.driver, 20)
        field = wait.until(EC.presence_of_element_located(self.nature_of_goods_field))

        # Scroll element into view to avoid overlay interception
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", field)

        # Use JavaScript click if normal click fails
        try:
            wait.until(EC.element_to_be_clickable(self.nature_of_goods_field))
            field.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", field)

        # Clear and type the text
        field.clear()
        field.send_keys(goods_text)
        print(f"Entered Nature of Goods: {goods_text}")


    # def enter_commodity(self, commodity_text):
    #     """Selects a value (like 'PERISHABLE') in the Commodity dropdown field."""
    #     # XPath for the input field tied to Commodity
    #     commodity_input_xpath = "//label[normalize-space(text())='Commodity']/following::input[1]"

    #     # XPath for dropdown option
    #     dropdown_option_xpath = f"//div[contains(@class,'igx-drop-down__item')]//span[normalize-space(text())='{commodity_text}']"

    #     # Click and type/select
    #     commodity_input = self.wait.until(EC.element_to_be_clickable((By.XPATH, commodity_input_xpath)))
    #     commodity_input.click()
    #     commodity_input.clear()
    #     commodity_input.send_keys(commodity_text)

    #     # Wait for dropdown suggestion to appear and click the exact match
    #     option = self.wait.until(EC.element_to_be_clickable((By.XPATH, dropdown_option_xpath)))
    #     option.click()  
        
# NEW COMMODITY (START)    

    def enter_commodity(self, value="PERISHABLE"):
        """Select a value from the Commodity autocomplete dropdown."""

        # 1. Click the Commodity input field
        commodity_input = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,
                "(//label[contains(., 'Commodity')]/following::input[1])[1]"
            ))
        )
        commodity_input.clear()
        commodity_input.send_keys(value)
        time.sleep(2) 
        commodity_input.send_keys(Keys.TAB)
        # 2. Wait for dropdown option and click
        # option = self.wait.until(
        #     EC.element_to_be_clickable((By.XPATH,
        #         f"//igx-drop-down-item//div[contains(normalize-space(.), '{value}')]"
        #     ))
        # )
        # option.click()

# NEW COMMODITY (END)   

    def select_shc_option(self):
        wait = WebDriverWait(self.driver, 10)
        
        # Click on the SHC dropdown
        wait.until(EC.element_to_be_clickable(self.SHC_DROPDOWN)).click()

        # Wait for the dropdown option and click
        wait.until(EC.element_to_be_clickable(self.SHC_OPTION_ACT)).click() 
        time.sleep(5)        


    def select_handling_location(self):
        # Step 1: Click input
        input_elem = WebDriverWait(self.driver, 15).until(
        EC.visibility_of_element_located(self.handling_location_input)
        )
        # Scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", input_elem)

        # Optional: small pause to stabilize after scroll
        time.sleep(0.5)

        # Step 2: Send keys to filter list
        input_elem.send_keys("TAESCOL_TC1 - TAESCOL_TC1")
        time.sleep(2)
        input_elem.send_keys(Keys.TAB)


    def enter_gha(self, gha_value):
        print(f"Entering GHA: {gha_value}")

        # Step 1: Wait for field to be clickable
        gha_field = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.gha_input)
        )
        # Step 2: Send GHA value
        gha_field.send_keys(gha_value)
        time.sleep(5)
        gha_field.send_keys(Keys.TAB)
        time.sleep(5)  # Small buffer if dropdown appears

    def click_add_dimension(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.add_dimension_button)
        ).click()        

    def wait_for_cargo_info_popup(self):
        WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.cargo_info_popup)
        )        
        time.sleep(2)

    def enter_pieces(self, pieces_value):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.pieces_input)
        ).send_keys(pieces_value)    
        time.sleep(2)

    def enter_length(self, length_value):
        Length = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.length_input)
        )
        Length.clear()
        Length.send_keys(length_value)
        time.sleep(2)
        

    def enter_width(self, width_value):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.width_input)
        ).send_keys(width_value)     
        time.sleep(2)           

    def enter_height(self, height_value):
        Height = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.height_input)
        )
        Height.send_keys(height_value)
        Height.send_keys(Keys.TAB)  
        time.sleep(2)   

    def select_uom_cm(self):
        UOM = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.UOM_CM_OPTION)
            )
        UOM.click()    
                   

    def get_total_volumetric_wt(self):
        by, value = self.Tot_Volumetric_WT
        # Wait until value is non-empty
        WebDriverWait(self.driver, 10).until(
            lambda d: d.find_element(by, value).get_attribute("value").strip() != ""
        )
        wt_input = self.driver.find_element(by, value)
        time.sleep(5)
        return wt_input.get_attribute("value").strip()
                    

    def click_popup_save(self):
        by, value = self.Popup_Save_Button
        wait = WebDriverWait(self.driver, 10)
        
        # Wait for the button to be clickable
        save_button = wait.until(EC.element_to_be_clickable((by, value)))
        
        # Optionally scroll into view if necessary
        self.driver.execute_script("arguments[0].scrollIntoView(true);", save_button)
        
        # Now click
        save_button.click()
        print("Clicked Popup-SAVE button")

    def wait_for_create_quick_awb(self):
        self.wait.until(EC.visibility_of_element_located(self.CREATE_QUICK_AWB_TEXT))

# Click on AWB Save button & wait for Popup message 

    # Action method
    def click_save_and_wait_for_success(self):
        # Click SAVE
        time.sleep(5)
        save_button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.SAVE_BUTTON))
        save_button.click()
        print("Clicked SAVE button")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", save_button)

        time.sleep(5)
        # Wait for green success popup
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.SUCCESS_POPUP))
        print("Green success popup appeared")                    # self.driver.execute_script("arguments[0].scrollIntoView(true);", save_button)
        # time.sleep(1)  # Small delay to allow any animation to settle
        time.sleep(5)