from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
import time
from datetime import datetime, timedelta

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = "https://qa-stellarburgers.education-services.ru"

    def open_url(self, relative_url=""):
        self.driver.get(f"{self.base_url}{relative_url}")

    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_element_located(locator))

    def click(self, locator, time_out_in_seconds=10):
        element = WebDriverWait(self.driver, time_out_in_seconds).until(EC.element_to_be_clickable(locator))
        end_time = datetime.now() + timedelta(seconds=time_out_in_seconds)
        while datetime.now() < end_time:
            try:
                element.click()
                return
            except (ElementClickInterceptedException, StaleElementReferenceException):
                time.sleep(0.2)    
        element.click()

    def send_keys(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def wait_for_url_contains(self, url_substring, time=10):
        try:
            return WebDriverWait(self.driver, time).until(EC.url_contains(url_substring))
        except:
            return False
        
    def wait_for_url(self, expected_url, time=10):
        try:
            return WebDriverWait(self.driver, time).until(EC.url_to_be(expected_url))
        except:
            return False

    def wait_for_element_to_disappear(self, locator, time=10):
        try:
            return WebDriverWait(self.driver, time).until(EC.invisibility_of_element_located(locator))
        except:
            return False
        
    def wait_for_counter_to_increase(self, locator, time_out=5):
        def get_current_number(driver):
            try:
                elements = driver.find_elements(*locator)
                if elements and elements[0].text.strip():
                    return int(elements[0].text.strip())
                return 0
            except:
                return 0
        return WebDriverWait(self.driver, time_out).until(lambda driver: get_current_number(driver) > 0)
    
    def wait_for_text_to_change(self, locator, old_text, time_out=10):
        def text_has_changed(driver):
            try:
                element = driver.find_element(*locator)
                current_text = element.text.strip()
                return current_text and current_text != str(old_text)
            except:
                return False
        return WebDriverWait(self.driver, time_out).until(text_has_changed)
    
    def wait_for_element_text_to_be_not_empty(self, locator, time_out=10):
        try:
            return WebDriverWait(self.driver, time_out).until(lambda driver: driver.find_element(*locator).text.strip() != "")
        except:
            return False
        
    def get_clean_int_ids_from_elements(self, locator):
        try:
            elements = self.driver.find_elements(*locator)
            return [
                int(el.text.replace("#", "").strip()) 
                for el in elements 
                if el.text.replace("#", "").strip().isdigit()
            ]
        except:
            return []