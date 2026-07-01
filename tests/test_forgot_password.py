import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from locators.locators import ForgotPasswordLocators

class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_navigation_to_recovery_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_recover_password()
        
        with allure.step("Проверка перехода на страницу /forgot-password"):
            assert login_page.wait_for_url_contains("forgot-password")

    @allure.title("Ввод почты и клик по кнопке «Восстановить» - переход на страницу ввода")
    def test_navigation_to_entering_new_password(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.enter_email("test@example.com")
        forgot_password_page.click_recover()

        with allure.step("Проверка перехода на страницу /reset-password"):
            assert forgot_password_page.wait_for_url_contains("reset-password")

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его")
    def test_click_on_eye_activates_password_field(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.enter_email("test@example.com")
        forgot_password_page.click_recover()
        
        forgot_password_page.click_eye_icon()
        active_field = forgot_password_page.find_element(ForgotPasswordLocators.ACTIVE_PASSWORD_FIELD)
        
        with allure.step("Проверка активности поля"):
            assert active_field is not None
