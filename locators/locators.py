from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    INGREDIENT_BUN = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']/ancestor::a")
    INGREDIENT_COUNTER = (By.XPATH, "/html/body/div/div/main/section[1]/div[2]/ul[1]/a[2]/div[1]/p")
    BURGER_CONSTRUCTOR_ZONE = (By.CLASS_NAME, "BurgerConstructor_basket__29Cd7")
    MODAL_WINDOW = (By.XPATH, "//*[contains(@class, 'Modal_modal_')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_ID_MODAL = (By.XPATH, "/html/body/div/div/section/div[1]/div/h2")

class LoginPageLocators:
    RECOVER_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")

class ForgotPasswordLocators:
    EMAIL_INPUT = (By.XPATH, "//input[@type='text']")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    PASSWORD_EYE_ICON = (By.CLASS_NAME, "input__icon")
    ACTIVE_PASSWORD_FIELD = (By.CLASS_NAME, "input_status_active")

class ProfilePageLocators:
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    LAST_ORDER_ID = (By.XPATH, "(//p[contains(text(), '#')])[last()]")

class FeedPageLocators:
    FIRST_ORDER = (By.XPATH, "(//a[contains(@href, '/feed/')])")
    MODAL_ORDER_DETAILS = (By.XPATH, "//div[contains(@class, 'Modal_modal')]//h2[contains(@class, 'text_type_main-medium')]")
    FEED_ORDER_IDS = (By.XPATH, "//a[contains(@href, '/feed/')]//*[contains(@class, 'number') or contains(@class, 'digits')]")
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_LIST = (By.XPATH, "//*[contains(@class, 'OrderFeed_list_ready') or contains(@class, 'OrderFeed_orderList')]//li")
