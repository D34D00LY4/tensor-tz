import time
from selenium.webdriver.common.by import By
from .basepage import BasePage

class ContactsPage(BasePage):
    """Класс для страницы контактов СБИС"""
    
    # Локаторы
    TENSOR_BANNER = (By.CLASS_NAME, "sbisru-Contacts__logo-tensor")
    REGION_SELECTOR = (By.CSS_SELECTOR, ".sbis_ru-Region-Chooser__text.sbis_ru-link")
    PARTNERS_LIST = (By.CLASS_NAME, "controls_list_theme-sbisru")
    REGION_ELEMENT = (By.CLASS_NAME, "sbis_ru-Region-Panel__item")
    CITY_ID_2 = (By.ID, "city-id-2")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://saby.ru/contacts"
    
    def open(self):
        self.driver.get(self.url)
        return self
    
    def go_to_tensor(self):
        self.click(self.TENSOR_BANNER)
        self.switch_to_new_window()
        from .tensor_page import TensorPage
        return TensorPage(self.driver)
    
    def get_current_region(self):
        region_elements = self.find_elements(self.REGION_SELECTOR)
        return region_elements[1].text if len(region_elements) > 1 else None
    
    def change_region(self):
        region_elements = self.find_elements(self.REGION_SELECTOR)
        region_elements[1].click()
        
        region_element = self.find_elements(self.REGION_ELEMENT)
        region_element[42].click()
        
        time.sleep(1)
        
        return self
    
    def get_partners_list(self):
        return self.find_visible_element(self.PARTNERS_LIST)
    
    def get_city_text(self):
        return self.get_text(self.CITY_ID_2)