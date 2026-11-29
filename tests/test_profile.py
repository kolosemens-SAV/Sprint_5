import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from config import BASE_URL
from locators.locators import MainPageLocators, LoginPageLocators, ProfilePageLocators


class TestProfile:
    def test_go_to_personal_account(self, driver, logged_in_user):
        """Переход в личный кабинет по клику на «Личный Кабинет»."""
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        logout_button = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )
        assert logout_button.is_displayed()

    def test_go_from_profile_to_constructor(self, driver, logged_in_user):
        """Переход из ЛК в конструктор по кнопке «Конструктор»."""
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )

    def test_go_from_profile_to_constructor_via_logo(self, driver, logged_in_user):
        """Переход из ЛК в конструктор по клику на логотип."""
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*MainPageLocators.LOGO).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )

    def test_logout(self, driver, logged_in_user):
        """Выход из аккаунта по кнопке «Выйти»."""
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )
        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()
        login_button = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_SUBMIT)
        )
        assert login_button.is_displayed()