from selenium.webdriver.common.by import By
from .basepage import BasePage

class MainPage(BasePage):
    
    MENU_BUTTON = (By.CLASS_NAME, "sbisru-MenuPopupTemplate__title")
    CONTACTS_LINK = (By.CLASS_NAME, "sbisru-link")
    DOWNLOAD_LINK = (By.XPATH, "//*[contains(text(), 'Скачать локальные версии')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://saby.ru"
    
    def open(self):
        self.driver.get(self.url)
        return self
    
    def open_contacts(self):
        self.hover(self.MENU_BUTTON)
        self.click(self.CONTACTS_LINK)
        from .contacts_page import ContactsPage
        return ContactsPage(self.driver)
    
    def open_download_page(self):
        self.click(self.DOWNLOAD_LINK)
        from .download_page import DownloadPage
        return DownloadPage(self.driver)