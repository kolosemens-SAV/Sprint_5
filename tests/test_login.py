import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from config import BASE_URL
from locators.locators import MainPageLocators, LoginPageLocators


class TestLogin:
    def test_login_from_main_page(self, driver, registered_user):
        """Вход по кнопке «Войти в аккаунт» на главной."""
        email, password = registered_user
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()

        buns = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )
        assert buns.is_displayed()

    def test_login_via_personal_account(self, driver, registered_user):
        """Вход через кнопку «Личный Кабинет»."""
        email, password = registered_user
        driver.get(f"{BASE_URL}/")
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()

        account_button = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        )
        assert account_button.is_displayed()

    def test_login_via_register_form(self, driver, registered_user):
        """Вход через кнопку «Войти» на форме регистрации."""
        email, password = registered_user

        # Открываем страницу входа и переходим на форму регистрации по ссылке
        driver.get(f"{BASE_URL}/login")
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        # На форме регистрации нажимаем ссылку «Войти» (не переходим по URL)
        login_link = WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(LoginPageLocators.LOGIN_LINK)
        )
        login_link.click()

        # Вводим данные и входим
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()

        buns = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )
        assert buns.is_displayed()

    def test_login_via_recover_form(self, driver, registered_user):
        """Вход через кнопку «Войти» на форме восстановления пароля."""
        email, password = registered_user

        # Открываем страницу входа и переходим на форму восстановления по ссылке
        driver.get(f"{BASE_URL}/login")
        driver.find_element(*LoginPageLocators.RECOVER_LINK).click()

        # На форме восстановления нажимаем ссылку «Войти» (не переходим по URL)
        login_link = WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(LoginPageLocators.LOGIN_LINK)
        )
        login_link.click()

        # Вводим данные и входим
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()

        buns = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
        )
        assert buns.is_displayed()