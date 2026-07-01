import allure
from pages.base_page import BasePage
from locators.locators import MainPageLocators, FeedPageLocators
from selenium.webdriver.support.ui import WebDriverWait

class FeedPage(BasePage):

    @allure.step("Открыть Ленту Заказов")
    def open(self):
        self.open_url("/feed")

    @allure.step("Перейти в Ленту Заказов через клик в шапке сайта")
    def open_with_click(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)
        self.wait_for_url_contains("/feed")

    @allure.step("Клик на первый заказ в ленте")
    def click_first_order(self):
        self.find_element(FeedPageLocators.FIRST_ORDER, time=15)
        self.click(FeedPageLocators.FIRST_ORDER)

    @allure.step("Проверка отображения модального окна с деталями заказа")
    def is_order_modal_displayed(self, time_out=10):
        try:
            return self.find_element(FeedPageLocators.MODAL_ORDER_DETAILS, time_out).is_displayed()
        except:
            return False

    @allure.step("Получение значения счетчика 'Выполнено за все время'")
    def get_total_orders_count(self):
        text_value = self.find_element(FeedPageLocators.TOTAL_COUNTER).text
        return int(text_value.strip())

    @allure.step("Получение значения счетчика 'Выполнено за сегодня'")
    def get_today_orders_count(self):
        text_value = self.find_element(FeedPageLocators.TODAY_COUNTER).text
        return int(text_value.strip())
    
    @allure.step("Ожидание обновления счетчика 'Выполнено за все время'")
    def wait_for_total_counter_to_change(self, old_value):
        self.wait_for_text_to_change(FeedPageLocators.TOTAL_COUNTER, old_value)

    @allure.step("Ожидание обновления счетчика 'Выполнено за сегодня'")
    def wait_for_today_counter_to_change(self, old_value):
        self.wait_for_text_to_change(FeedPageLocators.TODAY_COUNTER, old_value)
    
    @allure.step("Проверка наличия заказа #{order_id} в общей ленте")
    def is_order_in_feed(self, order_id, time_out=10):
        self.find_element(FeedPageLocators.FEED_ORDER_IDS, time_out)
        return int(order_id) in self.get_clean_int_ids_from_elements(FeedPageLocators.FEED_ORDER_IDS)

    @allure.step("Проверка, находится ли заказ в блоке 'В работе'")
    def is_order_in_progress(self, order_id, time_out=15):
        try:
            return WebDriverWait(self.driver, time_out).until(
                lambda driver: int(order_id) in self.get_clean_int_ids_from_elements(FeedPageLocators.IN_PROGRESS_LIST)
            )
        except:
            return False