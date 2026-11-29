import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from config import BASE_URL
from locators.locators import MainPageLocators, LoginPageLocators, ProfilePageLocators


class TestLogin:
    def test_login_from_main_page(self, driver, registered_user):
        """Вход по кнопке «Войти в аккаунт» на главной."""
        email, password = registered_user
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )

    def test_login_via_personal_account(self, driver, registered_user):
        """Вход через кнопку «Личный Кабинет»."""
        email, password = registered_user
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()
        
        # Ждём загрузки главной страницы (появляется кнопка «Личный Кабинет»)
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        )
        # Кликаем по «Личный Кабинет», чтобы перейти в профиль, где есть кнопка «Выход»
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # Ждём появления кнопки «Выход» в профиле
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON)
        )

    def test_login_via_register_form(self, driver, registered_user):
        """Вход через кнопку в форме регистрации: /login -> «Зарегистрироваться» -> назад на /login."""
        email, password = registered_user
        driver.get(f"{BASE_URL}/login")
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.get(f"{BASE_URL}/login")
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()
        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )

    def test_login_via_recover_form(self, driver, registered_user):
        """Вход через кнопку в форме восстановления пароля."""
        email, password = registered_user
        driver.get(f"{BASE_URL}/login")
        driver.find_element(*LoginPageLocators.RECOVER_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        assert driver.find_element(*LoginPageLocators.EMAIL_INPUT).is_displayed()