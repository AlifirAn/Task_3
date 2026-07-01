import allure
from pages.base_page import BasePage
from locators.locators import LoginPageLocators

class LoginPage(BasePage):
    
    @allure.step("Открыть страницу логина Stellar Burgers")
    def open(self):
        self.open_url("/login")


    @allure.step("Клик по ссылке 'Восстановить пароль'")
    def click_recover_password(self):
        self.click(LoginPageLocators.RECOVER_PASSWORD_LINK)