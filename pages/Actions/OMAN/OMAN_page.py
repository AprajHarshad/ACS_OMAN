from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import WebDriverException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException,
    ElementClickInterceptedException,
)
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

class OMANPage:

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
# LOGIN (START)
# ====================================================================================================
# For multiple login --------------------
    # def enter_credentials(self, username, password):
    #     self.driver.find_element(*Locators.username_input).send_keys(username)
    #     self.driver.find_element(*Locators.password_input).send_keys(password)

    def enter_credentials(self, username, password):
        wait = WebDriverWait(self.driver, 20)  # Increased timeout
    
        try:
            username_input = wait.until(EC.visibility_of_element_located(Locators.username_input))
            username_input.send_keys(username)
        except TimeoutException:
            print("❌ Username field not visible. Current URL:", self.driver.current_url)
            print(self.driver.page_source)
            raise

        try:
            password_input = wait.until(EC.visibility_of_element_located(Locators.password_input))
            password_input.send_keys(password)
        except TimeoutException:
            print("❌ Password field not visible. Current URL:", self.driver.current_url)
            print(self.driver.page_source)
            raise 


# -------------------------------------- OMAN START -----------

    def OMAN_enter_credentials(self, username, password):
        wait = WebDriverWait(self.driver, 60)  # Increased timeout
    
        try:
            username_input = wait.until(EC.visibility_of_element_located(Locators.OMAN_username_input))
            username_input.send_keys(username)
        except TimeoutException:
            print("❌ Username field not visible. Current URL:", self.driver.current_url)
            print(self.driver.page_source)
            raise

        try:
            password_input = wait.until(EC.visibility_of_element_located(Locators.OMAN_password_input))
            password_input.send_keys(password)
        except TimeoutException:
            print("❌ Password field not visible. Current URL:", self.driver.current_url)
            print(self.driver.page_source)
            raise 

# -------------------------------------- OMAN END -----------


    def enter_username(self, username):
        username_field = self.driver.find_element(By.ID, "username")
        username_field.clear()
        # username_field.send_keys(username)
        username_field.send_keys(username.strip() if username else "")

    def enter_password(self, password):
        password_field = self.driver.find_element(By.ID, "password")  # Adjust locator
        password_field.clear()
        # password_field.send_keys(password)
        password_field.send_keys(password.strip() if password else "")    

    # def click_OMAN_login(self):
    #     self.driver.find_element(*Locators.OMAN_SignIn).click()
    #     time.sleep(5)  

    def click_OMAN_login(self):
        try:
            self.driver.find_element(*Locators.OMAN_SignIn).click()
            time.sleep(2)
        except:
            pass   # first click failed

        # Verify it's really clicked, otherwise try again
        try:
            element = self.driver.find_element(*Locators.OMAN_SignIn)
            if element.is_displayed():    # still visible → second click
                element.click()
                time.sleep(2)
        except:
            pass


# ====================================================================================================
# LOGIN (END)
# ====================================================================================================


# ------------------------------------ DASHBOARD -------------------------------------------

    # def is_OMAN_dashboard_displayed(self):
    #     try:
    #         WebDriverWait(self.driver, 500).until(
    #         EC.visibility_of_element_located(Locators.OMAN_dashboard_header)
    #         )
    #         time.sleep(1)
    #         print(f"INSIDE DASHBOARD PAGE") 
    #         return self.driver.find_element(*Locators.OMAN_dashboard_header).is_displayed()
    #     except Exception as e:
    #         raise AssertionError(str(e))  # ✅ CORRECT
    #     return False
    
    def is_OMAN_dashboard_displayed(self):
        try:
            # wait until DOM ready
            WebDriverWait(self.driver, 60).until(
                lambda d: d.execute_script('return document.readyState') == 'complete'
            )
            # optional extra wait for JS async calls
            time.sleep(1)
            # wait for the dashboard header
            WebDriverWait(self.driver, 60000).until(
                EC.visibility_of_element_located(Locators.OMAN_dashboard_header)
            )
            print("INSIDE DASHBOARD PAGE")
            time.sleep(3)
            return self.driver.find_element(*Locators.OMAN_dashboard_header).is_displayed()

        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
            return False

    def is_adhoc_requests_label_displayed(self):
        try:
            # wait until DOM ready
            WebDriverWait(self.driver, 60).until(
                lambda d: d.execute_script('return document.readyState') == 'complete'
            )
            # optional extra wait for JS async calls
            time.sleep(1)
            # START              
            element = self.wait.until(
                EC.visibility_of_element_located(Locators.EXPORT_ADHOC_REQUESTS_LABEL)
            )
            return element.is_displayed()
        except:
            return False

    def click_1Y(self):
        try:
            # wait until DOM ready
            WebDriverWait(self.driver, 60).until(
                lambda d: d.execute_script('return document.readyState') == 'complete'
            )
            # optional extra wait for JS async calls
            time.sleep(1)
            # START             
            wait = WebDriverWait(self.driver, 60)
            oneY_btn = wait.until(EC.element_to_be_clickable(Locators.LCCT_1Y))
            oneY_btn.click()
            time.sleep(3)
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        
    def click_Dashboard_feature(self):
        go_to_export = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,"//h1[normalize-space()='Ad-hoc Requests']/ancestor::div//a[normalize-space()='GO TO Export']"))
        )
        go_to_export.click()
 

    def LCCT_expand_sidebar(self):
        try:
            wait = WebDriverWait(self.driver, 60)
            toggle_btn = wait.until(EC.element_to_be_clickable(Locators.LCCT_sidebar_toggle))
            toggle_btn.click()
            print("✅ Sidebar toggle button clicked successfully.")
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT           


    def enter_text_in_LCCT_sidebar_search(self, search_text):
        try:
            LCCT_Menu_Search = (By.XPATH, "//input[@placeholder='Search']")
            print(f"🔍 Trying to enter 'search_text' in the LCCT sidebar search...")
            search_input = WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located(LCCT_Menu_Search)
            )
            search_input.clear()
            search_input.send_keys(search_text)
            print(f"✅ Entered 'search_text' in sidebar search.")
        except TimeoutException:
            print("❌ Sidebar search input not found or not visible.")
            self.driver.save_screenshot("sidebar_search_not_found.png")
            raise

    def exports_job_maintenance(self):
        try:
            wait = WebDriverWait(self.driver, 60)
            oneY_btn = wait.until(EC.element_to_be_clickable(Locators.Export_Job_Maintenance))
            oneY_btn.click()
            time.sleep(2)
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT 

    def messaging_tracker(self):
        try:
            wait = WebDriverWait(self.driver, 60)
            oneY_btn = wait.until(EC.element_to_be_clickable(Locators.Messaging_Tracker))
            oneY_btn.click()
            time.sleep(20)
        except Exception as e:
            print(f"❌ Failed to click Exports shipment button: {e}") 

    def search_stocks(self):
        try:
            wait = WebDriverWait(self.driver, 60)
            oneY_btn = wait.until(EC.element_to_be_clickable(Locators.Stocks))
            oneY_btn.click()
            time.sleep(2)
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT 

    def imports_job_maintenance(self):
        try:
            wait = WebDriverWait(self.driver, 60)
            oneY_btn = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//ul[@class='search-sidebar-menu']//li[@title='Import']//ul//div[@class='ng-star-inserted']//span[contains(text(),'Job Maintenance')]")))
            oneY_btn.click()
            time.sleep(2)
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT 

    def check_Imports_Job_List_Label(self):
        # xpath = "//span[contains(normalize-space(), 'Import Job List')]"
        # Ensure element exists in DOM
        element = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//span[contains(normalize-space(), 'Import Job List')]"))
        )

        # Force scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

        # Force Selenium to WAIT until it's visible (not just present)
        try:
            visible = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, "//span[contains(normalize-space(), 'Import Job List')]"))
            )
            return True
        except:
            # Last fallback: use JS getBoundingClientRect()
            return self.driver.execute_script(
                "var r = arguments[0].getBoundingClientRect(); return (r.width > 0 && r.height > 0);",
                element
            )

    def check_Messaging_Tracker_Label(self):
        # xpath = "//span[contains(normalize-space(), 'Import Job List')]"
        # Ensure element exists in DOM
        element = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//strong[normalize-space()='Messaging Tracker']"))
        )

        # Force scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

        # Force Selenium to WAIT until it's visible (not just present)
        try:
            visible = self.wait.until(
                EC.visibility_of_element_located((By.XPATH, "//strong[normalize-space()='Messaging Tracker']"))
            )
            return True
        except:
            # Last fallback: use JS getBoundingClientRect()
            return self.driver.execute_script(
                "var r = arguments[0].getBoundingClientRect(); return (r.width > 0 && r.height > 0);",
                element
            )
    
    def click_oman_new_job_button(self):
        self.driver.find_element(*Locators.OMAN_create_new_job).click()
        time.sleep(5)      

    def click_oman_quick_awb(self):
        self.driver.find_element(*Locators.OMAN_quick_awb_link).click()
        time.sleep(5)  

    def oman_create_stock(self):
        self.driver.find_element(*Locators.Create_Stock).click()
        time.sleep(5)          

    def check_Export_Create_Quick_AWB(self):
        try:
            WebDriverWait(self.driver, 500).until(
            EC.visibility_of_element_located(Locators.OMAN_create_new_awb_header)
            )
            time.sleep(1)
            print(f"INSIDE Create Quick AWB") 
            return self.driver.find_element(*Locators.OMAN_create_new_awb_header).is_displayed()
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return False

    # def oman_quick_AWB_save(self):
    #     self.driver.find_element(
    #     By.XPATH,
    #     "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[5]/app-quickawb[1]/section[1]/div[2]/div[1]/div[1]/button[1]"
    #     ).click()
    #     time.sleep(5)

    def oman_quick_AWB_save(self):
        wait = WebDriverWait(self.driver, 30)

        # 1️⃣ Wait till visible
        wait.until(
            EC.visibility_of_element_located(Locators.Create_Quick_AWB_Save)
        )

        # 2️⃣ Re-fetch element (avoid stale)
        btn = wait.until(
            EC.element_to_be_clickable(Locators.Create_Quick_AWB_Save)
        )

        # 3️⃣ Scroll into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", btn
        )

        time.sleep(0.5)

        # 4️⃣ Try normal click → fallback to JS
        try:
            btn.click()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            self.driver.execute_script("arguments[0].click();", btn)

        print("✅ Quick AWB SAVE button clicked")

    def oman_quick_AWB_RESET(self):
        wait = WebDriverWait(self.driver, 60)

        # 1️⃣ Wait till visible
        wait.until(
            EC.visibility_of_element_located(Locators.Create_Quick_AWB_RESET)
        )

        # 2️⃣ Re-fetch element (avoid stale)
        reset_btn = wait.until(
            EC.element_to_be_clickable(Locators.Create_Quick_AWB_RESET)
        )

        # 3️⃣ Scroll into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", reset_btn
        )

        time.sleep(0.5)

        # 4️⃣ Try normal click → fallback to JS
        try:
            reset_btn.click()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            self.driver.execute_script("arguments[0].click();", reset_btn)

        print("✅ Quick AWB RESET button clicked")

    def oman_quick_AWB_RESET_YES(self):
        Reset_confirmation = self.wait.until(
            EC.element_to_be_clickable(Locators.Create_Quick_AWB_RESET_YES)
        )
        Reset_confirmation.click()

    def is_gha_populated(self, timeout=60):
        try:
            time.sleep(10)            
            gha_element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//label[normalize-space()='GHA*']/ancestor::div[contains(@class,'igx-input-group')]//input")
                )
            )
            # //label[normalize-space()='GHA*']/ancestor::div[contains(@class,'igx-input-group')]//input
            gha_text = gha_element.text.strip()
            print(f"[DEBUG] GHA value: '{gha_text}'")

            return gha_text != ""
        except TimeoutException:
            # If element itself not found → treat as NOT populated
            return False

# ------------------------------------ DASHBOARD -------------------------------------------

    def check_Export_Job_List_Label(self):
        try:
            # wait until DOM ready
            WebDriverWait(self.driver, 60).until(
                lambda d: d.execute_script('return document.readyState') == 'complete'
            )
            # optional extra wait for JS async calls
            time.sleep(1)
            # START               
            WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(Locators.Export_Job_List_Label)
            )
            time.sleep(3)
            print(f"INSIDE Shipment Listing PAGE") 
            return self.driver.find_element(*Locators.Export_Job_List_Label).is_displayed()
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return False
    
    def check_Export_Job_Details_Label(self):
        try:
            WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(Locators.Export_Job_Details_Label)
            )
            time.sleep(3)
            print(f"INSIDE Shipment Listing PAGE") 
            return self.driver.find_element(*Locators.Export_Job_Details_Label).is_displayed()
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return False

    def check_Available_Stock_Label(self):
        try:
            WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(Locators.Available_Stock_Label)
            )
            time.sleep(3)
            print(f"INSIDE Shipment Listing PAGE") 
            return self.driver.find_element(*Locators.Available_Stock_Label).is_displayed()
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return False

    def check_Create_Stock_Label(self):
        try:
            WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(Locators.Create_Stock_page_header)
            )
            time.sleep(3)
            print(f"✅ Create Stock label is visible") 
            return True
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return False            
    
    def check_Create_Quick_AWB_Label(self):
        try:
            WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(Locators.OMAN_create_new_awb_header)
            )
            time.sleep(3)
            print(f"INSIDE Shipment Listing PAGE") 
            return self.driver.find_element(*Locators.OMAN_create_new_awb_header).is_displayed()
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return False    
    
    
# Quick AWB START 

       
    def enter_prefix(self, prefix_value):
        """Safely selects Prefix (e.g. '157') from IgniteUI dropdown"""
        try:
            prefix_input = self.wait.until(EC.visibility_of_element_located(self.prefix_input))

            # Scroll into view to ensure it’s not hidden behind header/footer
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", prefix_input)
            time.sleep(0.3)

            try:
                prefix_input.click()
            except ElementClickInterceptedException:
                # Use JavaScript click as fallback
                self.driver.execute_script("arguments[0].click();", prefix_input)

            # Type value
            prefix_input.clear()
            prefix_input.send_keys(prefix_value)
            time.sleep(0.5)

            # Wait for dropdown option to appear
            dropdown_option_xpath = f"//div[@role='listbox']//div[normalize-space(text())='{prefix_value}']"
            option = self.wait.until(EC.element_to_be_clickable((By.XPATH, dropdown_option_xpath)))

            # If overlay intercepts click, use ActionChains or JS click
            try:
                option.click()
            except ElementClickInterceptedException:
                ActionChains(self.driver).move_to_element(option).click().perform()

            print(f"✅ Selected Prefix value: {prefix_value}")
            time.sleep(3)
        except TimeoutException:
            print(f"❌ Timeout: Prefix value '{prefix_value}' not found.")
        
   
               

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
        


    def select_destination(self, dest_text):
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

# NEW DATE METHOD (START)        

    def enter_flt_date(self):
        """Open the calendar and select today's date."""

        # 1. Click the calendar icon
        calendar_icon = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//igx-input-group[@class='igx-input-group igx-input-group--prefixed igx-input-group--placeholder igx-input-group--required igx-input-group--filled igx-input-group--suffixed']//input[@placeholder='dd MMM yyyy']"))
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

    def enter_fltNo(self, fltNo):
        """Enter value in the Flt. No. field."""
        flight_no_xpath = "//label[normalize-space(text())='Flt. No. *']/following::input[1]"

        field = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//igx-input-group[@class='igx-input-group igx-input-group--required igx-input-group--focused']//input[@id='AirlineCarrierCode']"))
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

# Quick AWB END 


# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX


class ExportLocators:
    # Navigation & headers
    CREATE_EXPORT_JOB_BTN = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[1]/button[1]")
    # CREATE_EXPORT_JOB_BTN = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[1]/button[1]")
    EXPORT_JOB_DETAILS_FULL = (By.XPATH, "//button[contains(., 'JOB DETAILS') and contains(., 'FULL')]")
    CREATE_EXPORT_JOB_HEADER = (By.XPATH, "//h1[contains(., 'Create Export Job') or contains(., 'Create Export Job Details')]")

    # Shipment fields - robust by label
    LABEL_TEMPLATE = "//label[normalize-space()='{label}']"  # format label
    INPUT_AFTER_LABEL = "{label_xpath}/following-sibling::*//input|{label_xpath}/following::input[1]"
    SELECT_AFTER_LABEL = "{label_xpath}/following-sibling::*//select|{label_xpath}/following::select[1]"

    # Examples (you can keep using the label-based helpers above)
    EXPORT_SHIPPER = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[2]/div[1]/div[1]/app-commonshipperautocomplete[1]/form[1]/div[1]/div[2]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_CONSIGNEE = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[2]/div[1]/div[2]/app-commonshipperautocomplete[1]/form[1]/div[1]/div[2]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_REF_NO = (By.XPATH, "//input[@id='txtReferenceNo']")
    EXPORT_SHIPMENT_DATE = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[2]/div[3]/div[2]/div[1]/div[2]/button[1]")
    EXPORT_SHIPMENT_TIME = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[2]/div[3]/div[3]/div[1]/app-time[1]/form[1]/igx-time-picker[1]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_DEST_AIRPORTS = (By.XPATH, "//label[contains(text(),'Destination Airport')]/following::input[1]")
    EXPORT_DESTINATION = (By.XPATH, "//span[@title='VIR - Virginia ( South Africa ) ']")

    # Cargo
    EXPORT_TOTAL_PIECES = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[3]/div[1]/div[1]/app-cargosummary[1]/div[1]/form[1]/div[1]/div[1]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_GROSS_WEIGHT = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[3]/div[1]/div[1]/app-cargosummary[1]/div[1]/form[1]/div[1]/div[2]/div[1]/div[1]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_TOTAL_VOLUME = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[3]/div[1]/div[1]/app-cargosummary[1]/div[1]/form[1]/div[1]/div[3]/div[1]/div[1]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_SHC = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[3]/div[1]/div[1]/app-cargosummary[1]/div[1]/form[1]/div[2]/div[3]/div[1]/div[1]/dropdown[1]/div[1]/igx-combo[1]/igx-input-group[1]/div[1]/div[3]/input[1]")
    SHC = (By.XPATH, "//span[@title='490110 - PRINTED BOOKS']")
    EXPORT_COMMODITY = (By.XPATH, "(//label[contains(text(),'Commodity')]/following::input[1])[1]")
    COMMODITY = (By.XPATH, "//span[@title='GEN - GENERAL CARGO']")
    EXPORT_NATURE_OF_GOODS = (By.XPATH, "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[4]/app-createjob[1]/div[1]/form[1]/div[1]/div[1]/div[3]/div[1]/div[1]/app-cargosummary[1]/div[1]/form[1]/div[2]/div[4]/div[1]/igx-input-group[1]/div[1]/div[3]/input[1]")
    EXPORT_SAVE_JOB = (By.XPATH, "//button[normalize-space()='SAVE JOB']")

    # E-Docket
    EXPORT_E_DOCKET_UPLOAD = (By.XPATH, "//button[contains(., 'Upload') and contains(., 'E-Docket')]")
    EXPORT_E_DOCKET_SUBMIT = (By.XPATH, "//button[contains(., 'SUBMIT') and contains(., 'E-Docket')]")
    GENERIC_MESSAGE_TOAST = (By.XPATH, "//div[contains(@role,'alert') or contains(@class,'toast') or contains(@class,'notification')]")
    
    EXPORT_EDOCKET_UPLOAD_BTN = (By.XPATH, " ")
    EXPORT_EDOCKET_SUBMIT_BTN = (By.XPATH, " ")
    EXPORT_EDOCKET_MESSAGE = (By.XPATH, " ")

    # Assign AWB
    EXPORT_EDIT_BTN = (By.XPATH, "(//button[i[contains(@class,'fa-edit')]])[1]")
    EXPORT_ASSIGN_AWB_BTN = (By.XPATH, "//button[contains(., 'ASSIGN AWB') or contains(., 'Assign AWB')]")
    EXPORT_ASSIGN_AWB_SAVE = (By.XPATH, "//button[normalize-space()='Assign AWB SAVE' or contains(., 'Save') and contains(., 'AWB')]")
    EXPORT_AIRLINE_SELECT = (By.XPATH, "//label[contains(., 'Airline')]/following::select[1]")
    EXPORT_MAWB_INPUT = (By.XPATH, "//label[contains(., 'MAWB')]/following::input[1]")
    EXPORT_JOB_STATUS = (By.XPATH, "//td[contains(., 'Completed') or contains(., 'BOOKED')]")


    ASSIGN_AIRLINE_DROPDOWN = (By.XPATH, "//igx-input-group[@class='input-group igx-input-group igx-input-group--suffixed igx-input-group--required igx-input-group--invalid']//input[@role='combobox']")
    EXPORT_AIRLINE_OPTION = (By.XPATH, "//span[@title='OV - Salam Air']")   # first airline
    ASSIGN_MAWB_INPUT = (By.XPATH, "//input[@id='txtAWBNo']")
    EXPORT_ASSIGN_SAVE_BTN = (By.XPATH, "//button[normalize-space()='ASSIGN']")
    EXPORT_COMPLETED_STATUS = (By.XPATH, " ")

    # Adhoc rates
    EXPORT_ADD_ADHOC_RATE = (By.XPATH, "//button[contains(., '+ Ad hoc Rate') or contains(., 'Ad hoc')]")
    EXPORT_FREIGHT_RATE = (By.XPATH, "//label[contains(., 'Freight Rate')]/following::input[1]")
    EXPORT_PRODUCT_CODE = (By.XPATH, "//label[contains(., 'Product Code')]/following::select[1]")
    EXPORT_ADHOC_REMARKS = (By.XPATH, "//label[contains(., 'Remarks')]/following::textarea[1]")
    EXPORT_ADHOC_SEND = (By.XPATH, "//button[contains(., 'SEND') and contains(., 'Ad hoc')]")

    EXPORT_ADHOC_RATE_BTN = (By.XPATH, " ")
    EXPORT_FREIGHT_RATE_INPUT = (By.XPATH, " ")
    EXPORT_PRODUCT_CODE_DROPDOWN = (By.XPATH, " ")
    EXPORT_REMARKS_INPUT = (By.XPATH, " ")
    EXPORT_ADHOC_SEND_BTN = (By.XPATH, " ")

    # Booking
    EXPORT_FLIGHTS_TAB = (By.XPATH, "//button[@id='listview__tab-flight']")
    EXPORT_MANUAL_BOOKING_BTN = (By.XPATH, "//button[@class='ml-2 mb-2 new-btn-outlined new-btn-md ng-star-inserted']")
    EXPORT_FLIGHT_NO = (By.XPATH, "//input[@id='txtFlightNo']")
    # EXPORT_DEST_SELECT = (By.XPATH, "//label[contains(., 'Destination')]/following::select[1]")
    # EXPORT_AIRLINE_DATE = (By.XPATH, "//input[@type='date' and contains(@name,'flight')]")
    EXPORT_AIRLINE_TIME = (By.XPATH, "//igx-input-group[@class='igx-input-group igx-input-group--prefixed igx-input-group--placeholder igx-input-group--filled igx-input-group--suffixed']//input[@placeholder='HH:mm']")
    EXPORT_SEND_BOOKING = (By.XPATH, "//button[contains(., 'SEND BOOKING REQUEST')]")
    CONFIRM_POPUP_YES = (By.XPATH, "//button[normalize-space()='YES' or contains(@class,'confirm-yes')]")


    EXPORT_DESTINATION_DROPDOWN = (By.XPATH, "//igx-select[@id='igx-drop-down-74']//input[@role='combobox']")
    EXPORT_DATE_DROPDOWN = (By.XPATH, " ")
    EXPORT_TIME_DROPDOWN = (By.XPATH, " ")
    EXPORT_SEND_BOOKING_REQUEST = (By.XPATH, " ")
    EXPORT_CONFIRM_YES_BTN = (By.XPATH, " ")

    # Export Airline login
    EXPORT_ADHOC_RATE_HEADER = (By.XPATH, " ")
    EXPORT_ADHOC_FIRST_EYE = (By.XPATH, " ")
    EXPORT_ACCEPT_RATE_BTN = (By.XPATH, " ")

    EXPORT_BOOKING_REQUEST_HEADER = (By.XPATH, " ")
    EXPORT_BOOKING_FIRST_EYE = (By.XPATH, " ")
    EXPORT_CONFIRM_BOOKING_BTN = (By.XPATH, " ")

    # GHA/Booking actions
    EXPORT_BOOKING_SUBMIT_TO_GHA = (By.XPATH, "//button[contains(., 'Submit To GHA') or contains(., 'Submit to GHA')]")
    EXPORT_BOOKING_CONFIRMED_STATUS = (By.XPATH, " ")
    EXPORT_SUBMIT_TO_GHA_ARROW = (By.XPATH, " ")

    # Slot booking / Master Jobs
    MASTER_JOBS_TABLE_FIRST_ROW_EYE = (By.XPATH, "(//table//tr)[2]//button[contains(@aria-label,'view') or contains(., 'eye')]")
    EXPORT_GENERATE_TOKEN = (By.XPATH, "//button[contains(., 'GENERATE TOKEN')]")
    EXPORT_BOOK_SLOT_HEADER = (By.XPATH, "//h1[contains(., 'Book Slot') or contains(., 'Book Slot')]")
    EXPORT_SELECT_1HR_SLOT = (By.XPATH, "//button[contains(., '1 Hour') or contains(., '1-hour')]")
    EXPORT_VEHICLE_NO = (By.XPATH, "//label[contains(., 'Vehicle')]/following::input[1]")
    EXPORT_DRIVER_NAME = (By.XPATH, "//label[contains(., 'Driver Name')]/following::input[1]")
    EXPORT_DRIVER_MOB = (By.XPATH, "//label[contains(., 'Driver Mob') or contains(., 'Mobile')]/following::input[1]")
    EXPORT_DRIVER_LICENSE = (By.XPATH, "//label[contains(., 'License')]/following::input[1]")
    EXPORT_SAVE_SLOT = (By.XPATH, "//button[normalize-space()='SAVE' or contains(., 'Save')]")

    EXPORT_FIRST_MASTER_JOB_EYE = (By.XPATH, " ")
    EXPORT_GENERATE_TOKEN_BTN = (By.XPATH, " ")
    EXPORT_BOOK_SLOT_HEADER = (By.XPATH, " ")
    EXPORT_TIME_SLOT_1HOUR = (By.XPATH, " ")
    EXPORT_VEHICLE_NO = (By.XPATH, " ")
    EXPORT_DRIVER_NAME = (By.XPATH, " ")
    EXPORT_DRIVER_MOB = (By.XPATH, " ")
    EXPORT_DRIVER_LICENSE = (By.XPATH, " ")
    EXPORT_SAVE_SLOT_BTN = (By.XPATH, " ")

    # Yard Check-in / GHA
    YARD_TPS_USERNAME = (By.XPATH, "//label[contains(., 'Username')]/following::input[1]")
    YARD_TPS_PASSWORD = (By.XPATH, "//label[contains(., 'Password')]/following::input[1]")
    YARD_TPS_SIGNIN = (By.XPATH, "//button[contains(., 'Sign In')]")
    YARD_CHECKIN_HEADER = (By.XPATH, "//h1[contains(., 'YARD CHECK IN') or contains(., 'Yard Check In')]")
    YARD_FIRST_ROW_ARROW = (By.XPATH, "(//table[contains(., 'YARD')]/tr)[2]//button[contains(@aria-label,'expand') or contains(., 'arrow')]")
    EXPORT_YARD_CHECKIN_HEADER = (By.XPATH, " ")
    EXPORT_YARD_CHECKIN_FIRST_ARROW = (By.XPATH, " ")

    # GHA login and Slot Dock Summary
    GHA_USERNAME = (By.XPATH, "//label[contains(., 'Username')]/following::input[1]")
    GHA_PASSWORD = (By.XPATH, "//label[contains(., 'Password')]/following::input[1]")
    GHA_SIGNIN = (By.XPATH, "//button[contains(., 'Sign In')]")
    EXPORT_SLOT_DOCK_HEADER = (By.XPATH, "//h1[contains(., 'Slot Dock Summary')]")
    SLOT_DOCK_FIRST_EYE = (By.XPATH, "(//table[contains(., 'Slot Dock')]/tr)[2]//button[contains(., 'eye') or contains(@aria-label,'view')]")
    EXPORT_DOCK_IN_BTN = (By.XPATH, "//button[contains(., 'DOCK IN')]")
    EXPORT_ACTION_BTN = (By.XPATH, "//button[contains(., 'Action')]")
    EXPORT_MANUAL_WAREHOUSE_ACCEPT_SUBMIT = (By.XPATH, "//button[contains(., 'SUBMIT') and contains(., 'Warehouse')]")
    EXPORT_DOCK_OUT_BTN = (By.XPATH, "//button[contains(., 'DOCK OUT')]")
    EXPORT_SLOT_DOCK_SUMMARY_HEADER = (By.XPATH, " ")
    EXPORT_SLOT_DOCK_SUMMARY_EYE = (By.XPATH, " ")
    EXPORT_DOCK_IN_BUTTON = (By.XPATH, " ")
    EXPORT_ACTION_BUTTON = (By.XPATH, " ")
    EXPORT_WAREHOUSE_ACCEPT_SUBMIT_BTN = (By.XPATH, " ")
    EXPORT_DOCK_OUT_BUTTON = (By.XPATH, " ")
    MASTER_JOB_STATUS_CELL = (By.XPATH, " ")  # This verifies status later

    # Add Dimension
    ADD_DIMENSION_BTN = (By.XPATH, "//button[@class='mt-2 d-inline-block min-max-content small-text']")
    PIECES_INPUT = (By.XPATH, "(//input[contains(@class,'cargo-info')])[1]")
    LENGTH_INPUT = (By.XPATH, "(//input[contains(@class,'cargo-info')])[2]")
    WIDTH_INPUT = (By.XPATH, "(//input[contains(@class,'cargo-info')])[3]")
    HEIGHT_INPUT = (By.XPATH, "(//input[contains(@class,'cargo-info')])[4]")
    SAVE_CARGO_DETAIL_BTN = (By.XPATH, "(//button[contains(@class,'new-btn-primary mr-2') and normalize-space()='Save'])[3]")
    BOOKING_CONFIRMED_STATUS = (By.XPATH, " ")

DEFAULT_TIMEOUT = 15

class ExportPage:
    def __init__(self, driver, context=None, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.context = context  # optional behave context for storing generated values

    # REUSABLE WAIT --------------------------------------------------

    def wait_for_element(self, locator, timeout=DEFAULT_TIMEOUT):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            print(f"[ERROR] Element NOT found: {locator}")
            return None


    # def safe_click(self, locator):
    #     try:
    #         element = self.wait.until(EC.element_to_be_clickable(locator))
    #         element.click()
    #     except:
    #         element = self.wait.until(EC.presence_of_element_located(locator))
    #         self.driver.execute_script("arguments[0].click();", element)
            
    # SAFE CLICK -----------------------------------------------------

    def safe_click(self, locator, timeout=DEFAULT_TIMEOUT):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            print(f"[INFO] Clicked: {locator}")
            return element

        except (ElementClickInterceptedException, StaleElementReferenceException):
            # try JS click fallback
            element = self.wait_for_element(locator, timeout)
            if element:
                self.driver.execute_script("arguments[0].click();", element)
                print(f"[WARN] Clicked using JS: {locator}")
                return element

        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        return None


    # SAFE TYPE ------------------------------------------------------

    def safe_type(self, locator, text, timeout=DEFAULT_TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        if element:
            element.clear()
            element.send_keys(text)
            print(f"[INFO] Typed '{text}' into {locator}")
            return element
        else:
            print(f"[ERROR] safe_type failed: {locator}")
            return None


    # SAFE SELECT (for dropdowns) ------------------------------------

    def safe_select(self, locator, value, timeout=DEFAULT_TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        if element:
            try:
                Select(element).select_by_visible_text(value)
                print(f"[INFO] Selected '{value}' in {locator}")
            except:
                Select(element).select_by_value(value)
                print(f"[INFO] Selected value '{value}' in {locator}")
            return element
        else:
            print(f"[ERROR] safe_select failed: {locator}")
            return None
        
# ---------- Navigation & Header checks ----------

    # def click_export_new_job(self):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.CREATE_EXPORT_JOB_BTN)).click()
    #     print("✅ Clicked Export New Job")


    def click_export_new_job(self):

        max_hours = 100
        interval_sec = 30

        max_seconds = max_hours * 60 * 60
        start_time = time.time()

        while True:
            try:
                btn = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(ExportLocators.CREATE_EXPORT_JOB_BTN)
                )
                btn.click()
                print("✅ Clicked Export New Job")
                return

            except (TimeoutException, WebDriverException):
                elapsed = time.time() - start_time

                # timeout total limit
                if elapsed > max_seconds:
                    raise TimeoutException(f"Timeout {max_hours} hours exceeded for Export Job button.")

                print(f"⚠ Export Job button not clickable yet. Retrying in {interval_sec} sec... "
                    f"(Elapsed: {round(elapsed/3600,2)} hrs)")

                time.sleep(interval_sec)        

    def click_export_job_details_full(self):
        self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_JOB_DETAILS_FULL)).click()
        print("✅ Clicked Export JOB DETAILS - FULL DATA CAPTURE")

    def check_create_export_job_header(self):
        # 100 hours = 100*60*60 seconds
        wait = WebDriverWait(self.driver, 100 * 60 * 60)
        wait.until(
            EC.visibility_of_element_located(ExportLocators.CREATE_EXPORT_JOB_HEADER)
        )
        print("✅ Create Export Job page header visible")


    def click_export_full_data_capture(self):
        """Click the JOB DETAILS - FULL DATA CAPTURE option"""
        try:
            element = WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable((By.XPATH,
                    "/html[1]/body[1]/div[1]/microfrontendworkspace-root[1]/app-container[1]/div[1]/div[1]/section[1]/div[1]/microfrontendworkspace-export[1]/div[1]/app-masterpage[1]/div[1]/button[1]/div[1]/button[1]"
                ))
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            element.click()
            print("✅ Clicked: Export JOB DETAILS - FULL DATA CAPTURE")
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        
    def verify_create_export_job_header(self):
        """Verify the Create Export Job page header is displayed"""
        try:
            # wait until DOM ready
            WebDriverWait(self.driver, 60).until(
                lambda d: d.execute_script('return document.readyState') == 'complete'
            )
            # optional extra wait for JS async calls
            time.sleep(1)
            # START      
            header = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located((By.XPATH,
                    "//h2[@class='heading-job']"
                ))
            )
            assert header.is_displayed(), "Create Export Job header is not visible."
            print("✅ Verified: Create Export Job page header displayed")
        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        

    # ---------- Shipment ----------
    def select_export_shipper(self, shipper_name):
        try:
            # Wait for presence first
            input_box = self.wait.until(
                EC.presence_of_element_located(ExportLocators.EXPORT_SHIPPER)
            )

            # Scroll into view using JS
            self.driver.execute_script("arguments[0].scrollIntoView(true);", input_box)

            # Now wait for clickable
            input_box = self.wait.until(
                EC.element_to_be_clickable(ExportLocators.EXPORT_SHIPPER)
            )

            # Type shipper name
            input_box.clear()
            input_box.send_keys(shipper_name)
            time.sleep(2)  # Short pause for dropdown suggestion

            # Press TAB to select
            input_box.send_keys(Keys.TAB)
            time.sleep(2) 
            print(f"✅ Selected Export Shipper: {shipper_name}")

        except Exception as e:
            raise AssertionError(str(e))  # ✅ CORRECT
        time.sleep(10)


    def select_export_consignee(self, consignee_name):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_CONSIGNEE))
        fld.clear()
        fld.send_keys(consignee_name)
        time.sleep(2) 
        fld.send_keys(Keys.TAB)
        time.sleep(2)  # Short pause for dropdown suggestion
        print(f"✅ Selected Export Consignee: {consignee_name}")
        time.sleep(10)

    def enter_export_reference(self):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_REF_NO))
        fld.clear()
        # Generate a random 3-digit number
        random_number = random.randint(100, 999)
        # Build the reference number
        ref_no = f"AUTOMATION{random_number}"
        fld.send_keys(ref_no)
        print(f"✅ Export Reference Number entered: {ref_no}")
        time.sleep(10)

    def select_export_shipment_date(self):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SHIPMENT_DATE))
        fld.click()
        print(f"✅ Export Shipment Date set as Today")
        time.sleep(10)

    def select_export_shipment_time(self, time_str):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SHIPMENT_TIME))
        fld.clear()
        fld.send_keys(time_str)
        fld.send_keys(Keys.TAB)
        time.sleep(2)  # Short pause for dropdown suggestion
        print(f"✅ Export Shipment Time set: {time_str}")
        time.sleep(10)        

    def select_export_destination_airport(self, DEST):
        wait = WebDriverWait(self.driver, 20)

        # Click the destination input field
        destination_input = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DEST_AIRPORTS))
        destination_input.click()
        destination_input.send_keys(DEST)
        time.sleep(4)
        # Wait for dropdown to appear
        first_option = wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DESTINATION))
        # Click first option
        first_option.click()
        time.sleep(10)
      

    # ---------- Cargo ----------
    def enter_export_total_pieces(self, pieces):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_TOTAL_PIECES))
        fld.clear()
        fld.send_keys(str(pieces))
        fld.send_keys(Keys.TAB)
        print(f"✅ Export Total pieces: {pieces}")
        time.sleep(3)

    def enter_export_gross_weight(self, weight):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_GROSS_WEIGHT))
        fld.clear()
        fld.send_keys(str(weight))
        print(f"✅ Export Gross Weight: {weight}")
        time.sleep(3)

    def enter_export_total_volume(self, volume):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_TOTAL_VOLUME))
        fld.clear()
        fld.send_keys(str(volume))
        print(f"✅ Export Total Volume: {volume}")
        time.sleep(3)

    def enter_export_shc(self):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SHC))

        # Scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", fld)        
        fld.click()
        time.sleep(2)

        # Select SHC option
        shc = self.wait.until(EC.element_to_be_clickable(ExportLocators.SHC))
        shc.click()
        print(f"✅ Export SHC: Printed Books")
        time.sleep(5)

    def enter_export_commodity(self, Commodity):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_COMMODITY))

        # Scroll into view
        self.driver.execute_script("arguments[0].scrollIntoView(true);", fld)
        
        fld.clear()
        fld.send_keys(Commodity)
        time.sleep(4)
        # Wait for dropdown to appear
        commodity_option = self.wait.until(EC.element_to_be_clickable(ExportLocators.COMMODITY))
        # Click first option
        commodity_option.click()
        time.sleep(4)        
        print(f"✅ Export Commodity: {Commodity}")
        time.sleep(3)

    def enter_export_nature_of_goods(self, Nature_of_Goods):
        fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_NATURE_OF_GOODS))
        fld.clear()
        fld.send_keys(Nature_of_Goods)
        print(f"✅ Export Nature of Goods: {Nature_of_Goods}")
        time.sleep(3)

    def click_export_save_job(self):
        save_btn = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SAVE_JOB))
        save_btn.click()
        time.sleep(3)
        print("✅ Clicked on Export SAVE JOB")
        time.sleep(3)

    def enter_from_date(self):
        """Open the calendar and select today's date."""
        time.sleep(3)
        # 1. Click the calendar icon
        calendar_icon = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@class='col-12 ng-star-inserted']//div[@class='col px-2']//igx-icon[@title='Change Date'][normalize-space()='calendar_today']"))
        )
        calendar_icon.click()

        # 2. Click today's date (the cell marked with --current)
        today_date = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//igx-day-item[contains(@class,'igx-days-view__date--current')]//span")
            )
        )
        today_date.click()



# ---- Add Dimension START ----



# ---- Add Dimension END ----


# ---------- E-Docket ----------

    # def click_e_docket_upload(self, file_path=None):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_E_DOCKET_UPLOAD)).click()
    #     if file_path:
    #         # If the Upload control is a <input type=file>, find it and send path
    #         try:
    #             upload = self.driver.find_element(By.XPATH, "//input[@type='file']")
    #             upload.send_keys(file_path)
    #             print(f"✅ Uploaded E-Docket file: {file_path}")
    #         except Exception:
    #             raise AssertionError(str(e))  # ✅ CORRECT
    #     else:
    #         print("✅ Clicked E-Docket upload (no file provided)")

    def export_edocket_upload_file(self):
        """Click Upload File button on Export E-Docket screen"""
        try:
            button = self.wait.until(
                EC.element_to_be_clickable(ExportLocators.EXPORT_EDOCKET_UPLOAD_BTN)
            )
            button.click()
            print("Clicked Export E-Docket Upload button")
        except:
            self.driver.execute_script(
                "arguments[0].click();", 
                self.driver.find_element(*ExportLocators.EXPORT_EDOCKET_UPLOAD_BTN)
            )
            print("Upload button clicked using JS fallback")

    # def e_docket_submit_and_verify(self, expected_msg=None):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_E_DOCKET_SUBMIT)).click()
    #     print("✅ Clicked E-Docket SUBMIT")
    #     if expected_msg:
    #         toast = self.wait.until(EC.visibility_of_element_located(ExportLocators.GENERIC_MESSAGE_TOAST)).text
    #         assert expected_msg in toast, f"Expected '{expected_msg}' in '{toast}'"
    #         print(f"✅ E-Docket message verified: {toast}")

    def verify_export_edocket_message(self):
        """Verify Upload Success Message"""
        try:
            msg = self.wait.until(
                EC.visibility_of_element_located(ExportLocators.EXPORT_EDOCKET_MESSAGE)
            )
            print("Message found:", msg.text)
            return True
        except:
            print("Message NOT found!")
            return False

    def export_edocket_submit(self):
        """Click Submit button after upload"""
        try:
            submit = self.wait.until(
                EC.element_to_be_clickable(ExportLocators.EXPORT_EDOCKET_SUBMIT_BTN)
            )
            submit.click()
            print("Clicked Export E-Docket Submit")
        except:
            self.driver.execute_script(
                "arguments[0].click();",
                self.driver.find_element(*ExportLocators.EXPORT_EDOCKET_SUBMIT_BTN)
            )
            print("Submit clicked using JS fallback")

# ---------- Assign AWB ----------

    def click_edit_on_job_list(self):
        max_hours = 100
        retry_interval = 60   # 1 minute
        wait30 = WebDriverWait(self.driver, 30)

        max_seconds = max_hours * 3600
        start_time = time.time()

        # loop UNTIL the ASSIGN button becomes visible
        while True:

            # check if ASSIGN is visible, then break
            try:
                wait30.until(
                    EC.visibility_of_element_located(Locators.Export_Job_Details_Label)
                )
                print("🟩 ASSIGN AWB button is visible, stopping EDIT loop.")
                break
            except:
                pass   # ASSIGN not visible, so continue EDIT clicking

            # try clicking EDIT
            try:
                btn = WebDriverWait(self.driver, 60).until(
                    EC.element_to_be_clickable(ExportLocators.EXPORT_EDIT_BTN)
                )

                try:
                    btn.click()
                except:
                    self.driver.execute_script("arguments[0].click();", btn)

                print("🟩 Clicked EDIT on Job List. Waiting 1 minute to check again...")
                time.sleep(retry_interval)
                continue

            except Exception:
                elapsed = time.time() - start_time

                if elapsed > max_seconds:
                    raise TimeoutException(
                        f"EDIT did not lead to ASSIGN visibility in {max_hours} hours."
                    )

                raise AssertionError(str(e))  # ✅ CORRECT

                time.sleep(retry_interval)



    def click_export_assign_awb(self):
        wait30 = WebDriverWait(self.driver, 30)

        # Wait till visible
        wait30.until(
            EC.visibility_of_element_located(ExportLocators.EXPORT_ASSIGN_AWB_BTN)
        )

        # Wait till clickable
        btn = wait30.until(
            EC.element_to_be_clickable(ExportLocators.EXPORT_ASSIGN_AWB_BTN)
        )

        # Try direct click
        try:
            btn.click()
        except:
            # JS fallback
            self.driver.execute_script("arguments[0].click();", btn)

        print("Clicked Export ASSIGN AWB button")


    def select_export_airline(self):
        # 100 hours timeout
        long_wait = WebDriverWait(self.driver, 36)

        # must use presence first
        # long_wait.until(
        #     EC.presence_of_element_located(ExportLocators.ASSIGN_AIRLINE_DROPDOWN)
        # )

        # then visible
        long_wait.until(
            EC.visibility_of_element_located(ExportLocators.ASSIGN_AIRLINE_DROPDOWN)
        )

        # finally clickable
        dropdown = long_wait.until(
            EC.element_to_be_clickable(ExportLocators.ASSIGN_AIRLINE_DROPDOWN)
        )
        # click
        try:
            dropdown.click()
        except:
            self.driver.execute_script("arguments[0].click();", dropdown)
        # select option
        long_wait.until(
            EC.presence_of_element_located(ExportLocators.EXPORT_AIRLINE_OPTION)
        )
        long_wait.until(
            EC.visibility_of_element_located(ExportLocators.EXPORT_AIRLINE_OPTION)
        )
        option = long_wait.until(
            EC.element_to_be_clickable(ExportLocators.EXPORT_AIRLINE_OPTION)
        )
        try:
            option.click()
        except:
            self.driver.execute_script("arguments[0].click();", option)

        print("Selected Export Airline")        


    def enter_export_mawb(self):
        def generate_awb_number():
            serial_number = random.randint(1000000, 9999999)
            check_digit = serial_number % 7
            return f"{serial_number}{check_digit}"
        awb_number = generate_awb_number()
        print(f"Generated Air Way Bill Number: {awb_number}")

        mawb_field = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(ExportLocators.ASSIGN_MAWB_INPUT)
        )
        mawb_field.send_keys(awb_number)

    # def select_airline_and_enter_mawb(self, airline_text, mawb):
    #     sel = Select(self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_AIRLINE_SELECT)))
    #     sel.select_by_visible_text(airline_text)
    #     fld = self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_MAWB_INPUT))
    #     fld.clear()
    #     fld.send_keys(mawb)
    #     print(f"✅ Airline: {airline_text}, MAWB: {mawb}")

    def click_export_awb_save(self):
        # first click
        save_btn = self.wait.until(
            EC.element_to_be_clickable(ExportLocators.EXPORT_ASSIGN_SAVE_BTN)
        )
        try:
            save_btn.click()
        except:
            self.driver.execute_script("arguments[0].click();", save_btn)

        print("Clicked Export Assign AWB SAVE button")

        # wait 2 minutes
        time.sleep(120)   # 120 sec = 2 minutes

        # check if ASSIGN button appears again (if exists)
        try:
            assign_btn = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(ExportLocators.EXPORT_ASSIGN_SAVE_BTN)
            )
            try:
                assign_btn.click()
            except:
                self.driver.execute_script("arguments[0].click();", assign_btn)

            print("Assign SAVE appeared again and clicked")
        except:
            print("Assign SAVE button did not appear again within 2 minutes")


    def verify_export_completed_job_status(self):
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(ExportLocators.EXPORT_COMPLETED_STATUS)
            )
            print("Completed Job Status Found")
            return True
        except:
            print("Completed Job Status NOT visible")
            return False

    
# ---------- Ad hoc Rates ----------

    # def click_add_adhoc_rate(self):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_ADD_ADHOC_RATE)).click()
    #     print("✅ Clicked + Ad hoc Rate")

    # def enter_freight_rate_and_send(self, rate, product_code=None, remarks=None):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_FREIGHT_RATE)).send_keys(str(rate))
    #     if product_code:
    #         Select(self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_PRODUCT_CODE))).select_by_visible_text(product_code)
    #     if remarks:
    #         self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_ADHOC_REMARKS)).send_keys(remarks)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_ADHOC_SEND)).click()
    #     print(f"✅ Sent Ad hoc rate: {rate}")


    def click_export_adhoc_rate(self):
        """Click the + Ad hoc rate button on Export"""
        self.safe_click(ExportLocators.EXPORT_ADHOC_RATE_BTN)


    def enter_export_freight_rate(self, rate="1"):
        """Enter Export Freight Rate"""
        self.safe_type(ExportLocators.EXPORT_FREIGHT_RATE_INPUT, rate)

    def select_export_product_code(self, product_code="DEFAULT_CODE"):
        """Select product Code"""
        # If dropdown use select, otherwise click
        self.safe_select(ExportLocators.EXPORT_PRODUCT_CODE_DROPDOWN, product_code)

    def enter_export_remarks(self, remarks="Automation Remark"):
        """Enter remarks for Export"""
        self.safe_type(ExportLocators.EXPORT_REMARKS_INPUT, remarks)

    def click_export_adhoc_send(self):
        """Click SEND button"""
        self.safe_click(ExportLocators.EXPORT_ADHOC_SEND_BTN)


# Book Export Flight ----------

    # def fill_manual_booking(self, airline, destination, flight_date, flight_time):
    #     Select(self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_AIRLINE_DROPDOWN))).select_by_visible_text(airline)
    #     Select(self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DEST_SELECT))).select_by_visible_text(destination)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_AIRLINE_DATE)).send_keys(flight_date)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_AIRLINE_TIME)).send_keys(flight_time)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SEND_BOOKING)).click()
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.CONFIRM_POPUP_YES)).click()
    #     print("✅ Manual booking request sent and confirmed")

    def click_export_flights_tab(self):
        """Click Export Flights tab"""
        self.safe_click(ExportLocators.EXPORT_FLIGHTS_TAB)
        print("✔ Clicked Export Flights tab")
        time.sleep(3)

    def click_export_manual_booking(self):
        """Click Manual Booking"""
        self.safe_click(ExportLocators.EXPORT_MANUAL_BOOKING_BTN)
        print("✔ Clicked Export Manual Booking")
        time.sleep(3)

    def enter_export_flight_no(self, flightNo="2992"):
        """Select Airline"""
        self.safe_type(ExportLocators.EXPORT_FLIGHT_NO, flightNo)
        print("✔ Selected Export Airline")

    def select_export_space_allocation_code(self, product_code="(NA)Requesting Space Allocation, if Not Available Will Accept Alternative"):
        """Select Destination"""
        self.safe_select(ExportLocators.EXPORT_DESTINATION_DROPDOWN, product_code)
        print("✔ Selected Export Space Allocation Code")        

    # def select_export_flight_date(self):
    #     """Select Date"""
    #     self.safe_select(ExportLocators.EXPORT_DATE_DROPDOWN, value="2025-01-01")
    #     print("✔ Selected Export Airline Date")

    def select_export_flight_time(self, flighttime="23:23"):
        """Select Time"""
        self.safe_type(ExportLocators.EXPORT_AIRLINE_TIME, flighttime)
        print("✔ Selected Export Airline")


    def click_export_send_booking_request(self):
        """Send Booking Request"""
        self.safe_click(ExportLocators.EXPORT_SEND_BOOKING_REQUEST)
        print("✔ Clicked Send Booking Request")

    def click_export_booking_confirm_yes(self):
        """Click YES in popup"""
        self.safe_click(ExportLocators.EXPORT_CONFIRM_YES_BTN)
        print("✔ Booking confirmed")

# Export Airline login

    def verify_export_adhoc_rate_header(self):
        """Verify Adhoc Rate Page"""
        assert self.safe_get_text(ExportLocators.EXPORT_ADHOC_RATE_HEADER)
        print("✔ Verified Adhoc Rate header")


    def click_first_adhoc_rate_eye(self):
        """Open first entry"""
        self.safe_click(ExportLocators.EXPORT_ADHOC_FIRST_EYE)
        print("✔ Clicked first Adhoc eye icon")


    def click_export_accept_rate(self):
        """Click Accept Rate"""
        self.safe_click(ExportLocators.EXPORT_ACCEPT_RATE_BTN)
        print("✔ Clicked Accept Rate button")


    def verify_export_booking_request_header(self):
        """Verify booking request header"""
        assert self.safe_get_text(ExportLocators.EXPORT_BOOKING_REQUEST_HEADER)
        print("✔ Verified Booking Request header")


    def click_first_booking_request_eye(self):
        """Open first entry in table"""
        self.safe_click(ExportLocators.EXPORT_BOOKING_FIRST_EYE)
        print("✔ Clicked first Booking Request eye icon")


    def click_export_confirm_booking(self):
        """Confirm the booking"""
        self.safe_click(ExportLocators.EXPORT_CONFIRM_BOOKING_BTN)
        print("✔ Clicked confirm booking button")



# ---------- Book GHA / Submit to GHA ----------

    # def submit_to_gha(self):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_BOOKING_SUBMIT_TO_GHA)).click()
    #     print("✅ Submitted to GHA")

    def verify_export_booking_confirmed(self):
        """Verify Booking Confirmed status appears"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(ExportLocators.EXPORT_BOOKING_CONFIRMED_STATUS)
            )
            assert element.is_displayed()
            print("✔ Export Booking status = BOOKING CONFIRMED")
        except:
            print("❌ BOOKING CONFIRMED status was NOT found")
            raise

    def click_export_submit_to_gha(self):
        """Click Submit to GHA arrow"""
        try:
            self.safe_click(ExportLocators.EXPORT_SUBMIT_TO_GHA_ARROW)
            print("✔ Clicked Submit to GHA")
        except:
            print("❌ Submit to GHA not clickable")
            raise

# ---------- Book Slot ----------

    # def click_master_job_first_eye_and_generate_token(self):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.MASTER_JOBS_TABLE_FIRST_ROW_EYE)).click()
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_GENERATE_TOKEN)).click()
    #     print("✅ Clicked eye and Generate Token")

    # def check_book_slot_header(self):
    #     self.wait.until(EC.visibility_of_element_located(ExportLocators.EXPORT_BOOK_SLOT_HEADER))
    #     print("✅ Book Slot header visible")

    # def select_1hour_slot_and_fill_driver(self, vehicle_no, driver_name, driver_mobile, driver_license):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SELECT_1HR_SLOT)).click()
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_VEHICLE_NO)).send_keys(vehicle_no)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DRIVER_NAME)).send_keys(driver_name)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DRIVER_MOB)).send_keys(driver_mobile)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DRIVER_LICENSE)).send_keys(driver_license)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_SAVE_SLOT)).click()
    #     print("✅ Book slot and saved driver details")

    def click_export_first_master_job_eye(self):
        self.safe_click(ExportLocators.EXPORT_FIRST_MASTER_JOB_EYE)
        print("✔ Clicked eye icon of first master job")


    def click_export_generate_token(self):
        self.safe_click(ExportLocators.EXPORT_GENERATE_TOKEN_BTN)
        print("✔ Clicked Generate Token button")


    def verify_export_book_slot_header(self):
        self.wait.until(EC.visibility_of_element_located(
            ExportLocators.EXPORT_BOOK_SLOT_HEADER
        ))
        print("✔ Book Slot header is visible")


    def select_export_time_slot(self):
        self.safe_click(ExportLocators.EXPORT_TIME_SLOT_1HOUR)
        print("✔ Selected 1 hour time slot")


    def enter_export_vehicle_no(self, vehicle="TEST123"):
        self.safe_type(ExportLocators.EXPORT_VEHICLE_NO, vehicle)
        print("✔ Entered vehicle number")


    def enter_export_driver_name(self, name="Driver Test"):
        self.safe_type(ExportLocators.EXPORT_DRIVER_NAME, name)
        print("✔ Entered driver name")


    def enter_export_driver_mob(self, mobile="9876543210"):
        self.safe_type(ExportLocators.EXPORT_DRIVER_MOB, mobile)
        print("✔ Entered driver mobile")


    def enter_export_driver_license(self, license_no="LIC12345"):
        self.safe_type(ExportLocators.EXPORT_DRIVER_LICENSE, license_no)
        print("✔ Entered driver license")


    def click_export_book_slot_save(self):
        self.safe_click(ExportLocators.EXPORT_SAVE_SLOT_BTN)
        print("✔ Clicked Save")


# ---------- Yard Check-in ----------

    # def tps_login_and_search_yard_checkin(self, username, password):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.YARD_TPS_USERNAME)).send_keys(username)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.YARD_TPS_PASSWORD)).send_keys(password)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.YARD_TPS_SIGNIN)).click()
    #     print("✅ TPS logged in")

    # def check_yard_checkin_header(self):
    #     self.wait.until(EC.visibility_of_element_located(ExportLocators.YARD_CHECKIN_HEADER))
    #     print("✅ Yard Check In header visible")

    # def click_yard_first_row_arrow(self):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.YARD_FIRST_ROW_ARROW)).click()
    #     print("✅ Clicked arrow on first yard checkin row")

    def verify_export_yard_checkin_header(self):
        """Verify Yard Check In page header is visible"""
        self.wait.until(
            EC.visibility_of_element_located(
                ExportLocators.EXPORT_YARD_CHECKIN_HEADER
            )
        )
        print("✔ Export Yard Check-In page header visible")


    def click_export_yard_checkin_first_entry(self):
        """Click arrow of first entry in Yard Check In table"""
        self.safe_click(ExportLocators.EXPORT_YARD_CHECKIN_FIRST_ARROW)
        print("✔ Clicked first Yard Check-In entry arrow")

# ---------- GHA Login / Dock In/Out ----------

    # def gha_login(self, username, password):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.GHA_USERNAME)).send_keys(username)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.GHA_PASSWORD)).send_keys(password)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.GHA_SIGNIN)).click()
    #     print("✅ GHA logged in")

    # def check_slot_dock_header(self):
    #     self.wait.until(EC.visibility_of_element_located(ExportLocators.EXPORT_SLOT_DOCK_HEADER))
    #     print("✅ Slot Dock Summary header visible")

    # def open_first_slot_dock_and_dock_in(self):
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.SLOT_DOCK_FIRST_EYE)).click()
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DOCK_IN_BTN)).click()
    #     time.sleep(0.5)
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_ACTION_BTN)).click()
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_MANUAL_WAREHOUSE_ACCEPT_SUBMIT)).click()
    #     self.wait.until(EC.element_to_be_clickable(ExportLocators.EXPORT_DOCK_OUT_BTN)).click()
    #     print("✅ Performed Dock In -> Action -> Warehouse Accept -> Dock Out")

    # def check_dock_out_status_in_master_jobs(self):
    #     self.wait.until(EC.visibility_of_element_located(ExportLocators.EXPORT_DOCK_OUT_BTN))
    #     print("✅ Dock Out status is visible (verify in master jobs manually if needed)")



    # ================== ACTIONS ==================

    def verify_export_slot_dock_summary_header(self):
        """Check Export slot dock summary page header is visible"""
        self.wait_for_visible(ExportLocators.EXPORT_SLOT_DOCK_SUMMARY_HEADER)
        assert self.is_element_visible(ExportLocators.EXPORT_SLOT_DOCK_SUMMARY_HEADER), \
            "Export Slot Dock Summary header not visible"

    def click_export_slot_dock_summary_eye(self):
        """Click Eye icon of first entry"""
        self.safe_click(ExportLocators.EXPORT_SLOT_DOCK_SUMMARY_EYE)

    def click_export_dock_in(self):
        """Click DOCK IN"""
        self.safe_click(ExportLocators.EXPORT_DOCK_IN_BUTTON)

    def click_export_action_button(self):
        """Click Action button"""
        self.safe_click(ExportLocators.EXPORT_ACTION_BUTTON)

    def click_export_warehouse_accept_submit(self):
        """Click SUBMIT on Export Manual Warehouse Acceptance popup"""
        self.safe_click(ExportLocators.EXPORT_WAREHOUSE_ACCEPT_SUBMIT_BTN)

    def click_export_dock_out(self):
        """Click DOCK OUT"""
        self.safe_click(ExportLocators.EXPORT_DOCK_OUT_BUTTON)

    def verify_export_dock_out_status(self):
        """Validate Dock-Out status in Master Jobs table"""
        status_text = self.get_text(ExportLocators.MASTER_JOB_STATUS_CELL)
        assert "DOCK OUT" in status_text.upper(), "Export Dock Out not updated!"

# ---- Add Dimension START ----

    def verify_booking_confirmed_status(self):
        """Validate status 'BOOKING CONFIRMED' exists on page"""
        self.wait_for_visible(ExportLocators.BOOKING_CONFIRMED_STATUS)
        assert self.is_element_visible(ExportLocators.BOOKING_CONFIRMED_STATUS), \
            "BOOKING CONFIRMED is NOT displayed on screen!"


    def add_dimension(self):
        """Click Add Dimension button"""
        self.safe_click(ExportLocators.ADD_DIMENSION_BTN)


    def enter_pieces(self, value="10"):
        """Enter Pieces"""
        self.safe_type(ExportLocators.PIECES_INPUT, value)


    def enter_length(self, value="100"):
        """Enter Length"""
        self.safe_type(ExportLocators.LENGTH_INPUT, value)


    def enter_width(self, value="100"):
        """Enter Width"""
        self.safe_type(ExportLocators.WIDTH_INPUT, value)


    def enter_height(self, value="100"):
        """Enter Height"""
        self.safe_type(ExportLocators.HEIGHT_INPUT, value)


    def press_tab(self, times):
        """Press TAB multiple times"""
        element = self.driver.switch_to.active_element
        for _ in range(times):
            element.send_keys(Keys.TAB)


    def click_save_cargo_information_detail(self):
        """Click Save button"""
        self.safe_click(ExportLocators.SAVE_CARGO_DETAIL_BTN)
        time.sleep(4)



# ---------- Utilities ----------

    def wait_for_toast_and_get_text(self, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(ExportLocators.GENERIC_MESSAGE_TOAST)).text

    def generate_random_string(self, prefix='', length=6):
        suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
        value = f"{prefix}{suffix}"
        if self.context is not None:
            # store for reuse in behave steps
            setattr(self.context, 'last_generated', value)
        return value



# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX



class ExportACIPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 20)

    # ------------ UTIL ---------------
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value="AUTO"):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)

    def select_from_dropdown(self, locator, value="AUTO"):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        # placeholder drop selection
        element.send_keys(value)


    # ========================================================
    # EXPORT ACI SECTION
    # ========================================================

    EXPORT_ACI_LINK = (By.XPATH, "//a[text()='Export ACI']")

    ACI_PREFIX = (By.XPATH, "//input[@id='aciPrefix']")
    ACI_AWB = (By.XPATH, "//input[@id='aciAwb']")
    ACI_DESTINATION = (By.XPATH, "//input[@id='aciDestination']")
    ACI_PIECES = (By.XPATH, "//input[@id='aciPieces']")
    ACI_WEIGHT = (By.XPATH, "//input[@id='aciWeight']")
    ACI_SHC = (By.XPATH, "//input[@id='aciShc']")
    ACI_COMMODITY = (By.XPATH, "//input[@id='aciCommodity']")
    ACI_HSCC = (By.XPATH, "//input[@id='aciHscc']")
    ACI_DESCRIPTION = (By.XPATH, "//textarea[@id='aciDesc']")


    def click_export_aci(self):
        self.click(self.EXPORT_ACI_LINK)

    def enter_aci_prefix(self, value="123"):
        self.type(self.ACI_PREFIX, value)

    def enter_aci_awb(self, value="12345678"):
        self.type(self.ACI_AWB, value)

    def enter_aci_destination(self, value="DXB"):
        self.type(self.ACI_DESTINATION, value)

    def enter_aci_pieces(self, value="10"):
        self.type(self.ACI_PIECES, value)

    def enter_aci_weight(self, value="500"):
        self.type(self.ACI_WEIGHT, value)

    def enter_aci_shc(self, value="GEN"):
        self.type(self.ACI_SHC, value)

    def enter_aci_commodity(self, value="General Cargo"):
        self.type(self.ACI_COMMODITY, value)

    def enter_aci_hscc(self, value="1234"):
        self.type(self.ACI_HSCC, value)

    def enter_cargo_desc(self, value="Cargo Description"):
        self.type(self.ACI_DESCRIPTION, value)


    # ========================================================
    # SHIPPER SECTION
    # ========================================================

    SHIPPER_CODE = (By.XPATH, "//input[@id='shipperCode']")
    SHIPPER_NAME = (By.XPATH, "//input[@id='shipperName']")
    SHIPPER_PLACE = (By.XPATH, "//input[@id='shipperPlace']")
    SHIPPER_ADD1 = (By.XPATH, "//input[@id='shipperAdd1']")
    SHIPPER_ADD2 = (By.XPATH, "//input[@id='shipperAdd2']")
    SHIPPER_AREA = (By.XPATH, "//input[@id='shipperArea']")
    SHIPPER_PHONE = (By.XPATH, "//input[@id='shipperPhone']")
    SHIPPER_EMAIL = (By.XPATH, "//input[@id='shipperEmail']")
    SHIPPER_FAX = (By.XPATH, "//input[@id='shipperFax']")
    SHIPPER_ACC = (By.XPATH, "//input[@id='shipperAccount']")
    SHIPPER_PIN = (By.XPATH, "//input[@id='shipperPin']")
    SHIPPER_BLOCK = (By.XPATH, "//input[@id='shipperBlock']")
    SHIPPER_CITY = (By.XPATH, "//input[@id='shipperCity']")

    def enter_shipper_code(self, v="SHP001"):
        self.type(self.SHIPPER_CODE, v)

    def select_shipper_name(self, v="XYZ Logistics"):
        self.select_from_dropdown(self.SHIPPER_NAME, v)

    def enter_place(self, v="Mumbai"):
        self.type(self.SHIPPER_PLACE, v)

    def enter_street_address_1(self, v="Street 1"):
        self.type(self.SHIPPER_ADD1, v)

    def enter_address_2(self, v="Street 2"):
        self.type(self.SHIPPER_ADD2, v)

    def enter_address_area(self, v="Area"):
        self.type(self.SHIPPER_AREA, v)

    def enter_phone(self, v="99999999"):
        self.type(self.SHIPPER_PHONE, v)

    def enter_email(self, v="xyz@mail.com"):
        self.type(self.SHIPPER_EMAIL, v)

    def enter_fax(self, v="1234"):
        self.type(self.SHIPPER_FAX, v)

    def enter_account(self, v="10001"):
        self.type(self.SHIPPER_ACC, v)

    def enter_pin_code(self, v="400001"):
        self.type(self.SHIPPER_PIN, v)

    def enter_address_block(self, v="Block 12"):
        self.type(self.SHIPPER_BLOCK, v)

    def enter_other_city(self, v="OTH"):
        self.type(self.SHIPPER_CITY, v)


    # ========================================================
    # CONSIGNEE
    # ========================================================

    CONSIGNEE_CODE = (By.XPATH, "//input[@id='conCode']")
    CONSIGNEE_NAME = (By.XPATH, "//input[@id='conName']")
    CONSIGNEE_ADD2 = (By.XPATH, "//input[@id='conAdd2']")

    def enter_consignee_code(self, v="C001"):
        self.type(self.CONSIGNEE_CODE, v)

    def select_consignee_name(self, v="ABC Imports"):
        self.select_from_dropdown(self.CONSIGNEE_NAME, v)

    def enter_consignee_street_2(self, v="Br Street"):
        self.type(self.CONSIGNEE_ADD2, v)


    # ========================================================
    # Notify Party
    # ========================================================

    SAME_AS_CONSIGNEE = (By.XPATH, "//input[@id='sameAsConsignee']")

    def check_same_as_consignee(self):
        self.click(self.SAME_AS_CONSIGNEE)


    # ========================================================
    # Agent Details
    # ========================================================

    AGENT_NAME = (By.XPATH, "//input[@id='agentName']")
    AGENT_CITY = (By.XPATH, "//input[@id='agentCity']")

    def enter_agent_name(self, value="Agent 1"):
        self.type(self.AGENT_NAME, value)

    def select_agent_city(self, value="Mumbai"):
        self.select_from_dropdown(self.AGENT_CITY, value)


    # ========================================================
    # Rate Line
    # ========================================================

    NOP = (By.XPATH, "//input[@id='nop']")
    SAVE_ACI = (By.XPATH, "//button[@id='saveAci']")
    SUBMIT_ACI = (By.XPATH, "//button[@id='submitAci']")

    def enter_nop(self, v="1"):
        self.type(self.NOP, v)

    def click_aci_save(self):
        self.click(self.SAVE_ACI)

    def click_aci_submit(self):
        self.click(self.SUBMIT_ACI)
