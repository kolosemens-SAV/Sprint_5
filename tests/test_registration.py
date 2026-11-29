import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from config import BASE_URL
from generators import generate_credentials
from locators.locators import RegistrationPageLocators, LoginPageLocators


class TestRegistration:
    def test_successful_registration(self, driver):
        """Успешная регистрация: имя — только буквы, email — валидный."""
        name, email, password = generate_credentials()
        driver.get(f"{BASE_URL}/register")
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegistrationPageLocators.REGISTER_SUBMIT).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_SUBMIT)
        )

    def test_registration_with_short_password(self, driver):
        """Ошибка при пароле короче 6 символов."""
        name, email, _ = generate_credentials()
        driver.get(f"{BASE_URL}/register")
        driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
        driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*RegistrationPageLocators.REGISTER_SUBMIT).click()

        error = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(RegistrationPageLocators.PASSWORD_ERROR)
        )
        assert error.is_displayed()