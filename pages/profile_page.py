import allure
from pages.base_page import BasePage
from locators.locators import ProfilePageLocators, MainPageLocators

class ProfilePage(BasePage):
    
    @allure.step("Перейти в профиль через клик в шапке сайта")
    def open_with_click(self):
        self.open_url("/")
        self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        self.wait_for_url_contains("/account/profile")
    
    @allure.step("Клик по вкладке 'История заказов'")
    def click_order_history(self):
        self.click(ProfilePageLocators.ORDER_HISTORY_BUTTON)
        self.wait_for_url_contains("/account/profile/orders")

    @allure.step("Клик по кнопке 'Выход'")
    def click_logout(self):
        self.click(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Получение номера последнего заказа из истории")
    def get_last_order_id(self, time_out=10):
        self.wait_for_element_text_to_be_not_empty(ProfilePageLocators.LAST_ORDER_ID, time_out)
        order_element = self.find_element(ProfilePageLocators.LAST_ORDER_ID, time_out)
        return order_element.text.replace("#", "").strip()
