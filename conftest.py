import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

from config import BASE_URL
from generators import generate_credentials
from locators.locators import (
    MainPageLocators,
    LoginPageLocators,
    RegistrationPageLocators,
)


@pytest.fixture
def driver():
    options = Options()
    options.add_argument('--no-proxy-server')
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture
def registered_user(driver):
    """Регистрирует пользователя: имя — в «Имя», email — в «Email»."""
    name, email, password = generate_credentials()

    driver.get(f"{BASE_URL}/register")
    driver.find_element(*RegistrationPageLocators.NAME_INPUT).send_keys(name)
    driver.find_element(*RegistrationPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationPageLocators.REGISTER_SUBMIT).click()

    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(LoginPageLocators.LOGIN_SUBMIT)
    )
    return email, password


@pytest.fixture
def logged_in_user(driver, registered_user):
    """Выполняет вход зарегистрированного пользователя."""
    email, password = registered_user

    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_SUBMIT).click()

    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.BUNS_SECTION)
    )
    return email, password