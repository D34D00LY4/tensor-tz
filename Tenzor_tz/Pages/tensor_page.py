from selenium.webdriver.common.by import By
from .basepage import BasePage

class TensorPage(BasePage):
    """Класс для сайта Тензор"""
    
    # Локаторы
    POWER_BLOCK = (By.CLASS_NAME, "tensor_ru-Index__block4-content")
    DETAILS_LINKS = (By.CLASS_NAME, "tensor_ru-link")
    PHOTO_WRAPPERS = (By.CLASS_NAME, "tensor_ru-About__block3-image-wrapper")
    
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://tensor.ru/"
    
    def open(self):
        self.driver.get(self.url)
        return self
    
    def scroll_to_power_block(self):
        self.scroll_to(self.POWER_BLOCK)
        return self
    
    def open_about_page(self):
        details_links = self.find_elements(self.DETAILS_LINKS)
        if len(details_links) > 1:
            details_links[1].click()
        return self
    
    def check_photos_size(self):
        photos = self.find_elements(self.PHOTO_WRAPPERS)
        
        sizes = []
        for i in range(4):
            size = photos[i].size
            sizes.append((size['width'], size['height']))
        
        width_set = {size[0] for size in sizes}
        height_set = {size[1] for size in sizes}
        
        assert len(width_set) == 1, f"Ширина фотографий не совпадает: {width_set}"
        assert len(height_set) == 1, f"Высота фотографий не совпадает: {height_set}"
        
        return True