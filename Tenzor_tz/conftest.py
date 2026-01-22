import pytest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe" 
    options.set_capability('pageLoadStrategy', 'normal')
    
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    yield driver
    
    driver.quit()

@pytest.fixture
def main_page(driver):
    
    from Pages.mainpage import MainPage
    return MainPage(driver).open()

@pytest.fixture
def contacts_page(driver):
    
    from Pages.contacts_page import ContactsPage
    return ContactsPage(driver).open()

@pytest.fixture(autouse=True)
def cleanup(driver):
    yield
    test_file = Path("Sbis1C_UF.epf")
    if test_file.exists():
        test_file.unlink()