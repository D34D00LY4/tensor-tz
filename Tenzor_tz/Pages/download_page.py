from selenium.webdriver.common.by import By
import wget
from pathlib import Path
from .basepage import BasePage

class DownloadPage(BasePage):
    ONEC_SECTION = (By.XPATH, "//*[contains(text(), '1С')]")
    DOWNLOAD_LINK = (By.XPATH, "//*[contains(text(), 'Скачать (4.49 МБ)')]")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://saby.ru/download"
    
    def open_onec_section(self):
        onec_elements = self.find_elements(self.ONEC_SECTION)
        self.driver.execute_script("arguments[0].click();", onec_elements[1])
        return self
    
    def download_file(self, save_path="Sbis1C_UF.epf"):
        download_element = self.find_visible_element(self.DOWNLOAD_LINK)
        download_url = download_element.get_attribute("href")
        
        wget.download(download_url, save_path)
        
        downloaded_file = Path(save_path)
        assert downloaded_file.exists(), f"Файл не был скачан"
        
        return downloaded_file