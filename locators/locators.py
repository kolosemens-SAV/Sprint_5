from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы (конструктор)."""

    # Кнопка «Войти в аккаунт» на главной
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")

    # Кнопка «Личный Кабинет» в шапке
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")

    # Логотип в шапке (ссылка на главную)
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]")

    # Кнопка «Конструктор» в шапке
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")

    # Вкладка «Булки»
    BUNS_SECTION = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Булки']]")

    # Вкладка «Соусы»
    SAUCES_SECTION = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Соусы']]")

    # Вкладка «Начинки»
    FILLINGS_SECTION = (By.XPATH, "//div[contains(@class, 'tab_tab')][.//span[text()='Начинки']]")

    # Активная вкладка конструктора (по классу tab_tab_type_current)
    ACTIVE_TAB = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current')]")

    # Активная вкладка конструктора по тексту (шаблон, подставляется название жанра)
    ACTIVE_TAB_WITH_TEXT = (
        By.XPATH,
        "//div[contains(@class, 'tab_tab_type_current')][.//span[text()='{genre}']]"
    )


class LoginPageLocators:
    """Локаторы страницы входа (/login)."""

    # Поле ввода email
    EMAIL_INPUT = (By.NAME, "name")

    # Поле ввода пароля (по кириллическому name — как в текущей вёрстке)
    PASSWORD_INPUT = (By.NAME, "Пароль")

    # Поле ввода пароля по типу — более устойчивый локатор
    PASSWORD_INPUT_BY_TYPE = (By.CSS_SELECTOR, "input[type='password']")

    # Кнопка «Войти» на странице входа
    LOGIN_SUBMIT = (By.XPATH, "//button[text()='Войти']")

    # Ссылка «Войти» на формах регистрации и восстановления пароля (внизу формы)
    LOGIN_LINK = (By.CSS_SELECTOR, "a.Auth_link__1fOlj[href='/login']")

    # Ссылка «Зарегистрироваться»
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")

    # Ссылка «Восстановить пароль»
    RECOVER_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class RegistrationPageLocators:
    """Локаторы страницы регистрации (/register)."""

    # Поле ввода имени
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")

    # Поле ввода email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")

    # Поле ввода пароля (по кириллическому name — как в текущей вёрстке)
    PASSWORD_INPUT = (By.NAME, "Пароль")

    # Поле ввода пароля по типу — более устойчивый локатор
    PASSWORD_INPUT_BY_TYPE = (By.CSS_SELECTOR, "input[type='password']")

    # Кнопка «Зарегистрироваться»
    REGISTER_SUBMIT = (By.XPATH, "//button[text()='Зарегистрироваться']")

    # Сообщение об ошибке «Некорректный пароль»
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")


class ProfilePageLocators:
    """Локаторы страницы личного кабинета."""

    # Кнопка «Выход» в личном кабинете
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")