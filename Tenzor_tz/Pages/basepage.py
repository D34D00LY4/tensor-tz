from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.action = ActionChains(driver)
    
    def find_clickable_element(self, locator, timeout=None): # поиск кликабельного элемента
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator)) 

    def find_visible_element(self, locator, timeout=None): # поиск видимого элемента
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    
    def find_elements(self, locator, timeout=None): # поиск множественных элементов
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))
    
    def click(self, locator): # нажать на видимый элемент
        element = self.find_visible_element(locator)
        element.click()
    
    def hover(self, locator): # навести курсор на видимый элемент
        element = self.find_visible_element(locator)
        self.action.move_to_element(element).perform()
    
    def scroll_to(self, locator): # прокрутить страницу до элемента
        element = self.find_visible_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    def switch_to_new_window(self): # перемещение драйвера на второе окно
        self.driver.switch_to.window(self.driver.window_handles[1])
    
    def get_text(self, locator): # вытащить текст из элемента
        return self.find_visible_element(locator).text
    
    def is_element_present(self, locator, timeout=5): # проверка есть ли элемент на странице
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except:
            return False