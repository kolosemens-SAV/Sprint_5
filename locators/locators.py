from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы (конструктор)."""
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    BUNS_SECTION = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Булки']]")
    SAUCES_SECTION = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Соусы']]")
    FILLINGS_SECTION = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Начинки']]")


class LoginPageLocators:
    """Локаторы страницы входа (/login)."""
    EMAIL_INPUT = (By.NAME, "name")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_SUBMIT = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    RECOVER_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class RegistrationPageLocators:
    """Локаторы страницы регистрации (/register)."""
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.NAME, "Пароль")
    REGISTER_SUBMIT = (By.XPATH, "//button[text()='Зарегистрироваться']")
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")


class ProfilePageLocators:
    """Локаторы страницы личного кабинета."""
    # Кнопка «Выход» — точный текст из HTML: <button ...>Выход</button>
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")