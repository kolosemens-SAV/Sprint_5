import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from routes import BASE_URL, ROUTES
from locators.locators import MainPageLocators


class TestConstructor:
    def test_switch_to_buns(self, driver):
        """Переключение на вкладку «Булки»: сначала уходим на «Соусы», потом возвращаемся."""
        driver.get(f"{BASE_URL}{ROUTES['main']}")

        # «Булки» активны по умолчанию — сначала переключаемся на «Соусы»
        sauces = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.SAUCES_SECTION)
        )
        sauces.click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, 'Соусы')
        )

        # Переключаемся обратно на «Булки» — JS-клик, чтобы обойти перекрытия
        buns = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(MainPageLocators.BUNS_SECTION)
        )
        driver.execute_script("arguments[0].click();", buns)

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, 'Булки')
        )
        active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
        assert 'Булки' in active_tab.text

    def test_switch_to_sauces(self, driver):
        """Переключение на вкладку «Соусы»."""
        driver.get(f"{BASE_URL}{ROUTES['main']}")
        sauces = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(MainPageLocators.SAUCES_SECTION)
        )
        sauces.click()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(MainPageLocators.ACTIVE_TAB, 'Соусы')
        )
        active_tab = driver.find_element(*MainPageLocators.ACTIVE_TAB)
        assert 'Соусы' in active_tab.text

    def test_switch_to_fillings(self, driver):
        """Переключение на вкладку «Начинки»."""
        driver.get(f"{BASE_URL}{ROUTES['main']}")

        fillings = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(MainPageLocators.FILLINGS_SECTION)
        )
        driver.execute_script("arguments[0].click();", fillings)

        # Локатор берём из модуля, а не объявляем в тесте
        active_tab_locator = (
            MainPageLocators.ACTIVE_TAB_WITH_TEXT[0],
            MainPageLocators.ACTIVE_TAB_WITH_TEXT[1].format(genre='Начинки'),
        )
        active_tab = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(active_tab_locator)
        )
        assert 'Начинки' in active_tab.text