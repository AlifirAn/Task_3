import allure
from pages.base_page import BasePage
from locators.locators import ForgotPasswordLocators

class ForgotPasswordPage(BasePage):

    @allure.step("Открыть страницу восстановления пароля")
    def open(self):
        self.open_url("/forgot-password")

    @allure.step("Ввод email для восстановления: {email}")
    def enter_email(self, email):
        self.send_keys(ForgotPasswordLocators.EMAIL_INPUT, email)

    @allure.step("Клик по кнопке 'Восстановить'")
    def click_recover(self):
        self.click(ForgotPasswordLocators.RECOVER_BUTTON)

    @allure.step("Клик по иконке 'Показать/скрыть пароль' (глаз)")
    def click_eye_icon(self):
        self.click(ForgotPasswordLocators.PASSWORD_EYE_ICON)
