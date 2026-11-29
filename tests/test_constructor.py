import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from config import BASE_URL
from locators.locators import MainPageLocators


class TestConstructor:
    def test_switch_to_buns(self, driver):
        driver.get(f"{BASE_URL}/")
        buns = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(MainPageLocators.BUNS_SECTION)
        )
        driver.execute_script("arguments[0].click();", buns)
        assert buns.is_displayed()

    def test_switch_to_sauces(self, driver):
        driver.get(f"{BASE_URL}/")
        sauces = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(MainPageLocators.SAUCES_SECTION)
        )
        driver.execute_script("arguments[0].click();", sauces)
        assert sauces.is_displayed()

    def test_switch_to_fillings(self, driver):
        driver.get(f"{BASE_URL}/")
        fillings = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(MainPageLocators.FILLINGS_SECTION)
        )
        driver.execute_script("arguments[0].click();", fillings)
        assert fillings.is_displayed()