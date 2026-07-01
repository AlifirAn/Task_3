import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage
from pages.profile_page import ProfilePage

class TestOrderFeed:

    @allure.title("Открытие всплывающего окна с деталями при клике на заказ")
    def test_open_order_modal_in_feed(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open()
        feed_page.click_first_order()
        with allure.step("Проверка открытия модального окна заказа"):
            assert feed_page.is_order_modal_displayed()

    @allure.title("Заказы пользователя из 'Истории заказов' отображаются в 'Ленте заказов'")
    def test_user_order_shows_in_general_feed(self, login_user):
        main_page = MainPage(login_user)
        main_page.add_ingredient_to_order()
        main_page.click_create_order()
        order_id = main_page.get_order_id_from_modal()
        main_page.close_modal()
        
        profile_page = ProfilePage(login_user)
        profile_page.open_with_click()
        profile_page.click_order_history()
        history_order_id = profile_page.get_last_order_id()
        with allure.step("Проверка что заказ пользователя есть в истории"):
            assert int(order_id) == int(history_order_id)

        feed_page = FeedPage(login_user)
        feed_page.open_with_click()
        with allure.step("Проверка что заказ из истории отображается в общей ленте"):
            assert feed_page.is_order_in_feed(order_id)

    @allure.title("Увеличение счетчика 'Выполнено за все время'")
    def test_total_counter_increases(self, login_user):
        feed_page = FeedPage(login_user)
        feed_page.open()
        first_count = feed_page.get_total_orders_count()
        
        main_page = MainPage(login_user)
        main_page.open()
        main_page.add_ingredient_to_order()
        main_page.click_create_order()
        main_page.get_order_id_from_modal()
        
        feed_page.open()
        feed_page.wait_for_total_counter_to_change(old_value=first_count)
        new_count = feed_page.get_total_orders_count()
        with allure.step("Проверка увеличения счетчика"):
            assert new_count > first_count

    @allure.title("Увеличение счетчика 'Выполнено за сегодня'")
    def test_today_counter_increases(self, login_user):
        feed_page = FeedPage(login_user)
        feed_page.open()
        first_count = feed_page.get_today_orders_count()
        
        main_page = MainPage(login_user)
        main_page.open()
        main_page.add_ingredient_to_order()
        main_page.click_create_order()
        main_page.get_order_id_from_modal()

        feed_page.open()
        feed_page.wait_for_today_counter_to_change(old_value=first_count)
        new_count = feed_page.get_today_orders_count()
        with allure.step("Проверка увеличения счетчика"):
            assert new_count > first_count

    @allure.title("Отображение номера заказа в блоке 'В работе'")
    def test_order_appears_in_progress(self, login_user):
        main_page = MainPage(login_user)
        main_page.add_ingredient_to_order()
        main_page.click_create_order()
        order_id = main_page.get_order_id_from_modal()
        main_page.close_modal()
        
        feed_page = FeedPage(login_user)
        feed_page.open_with_click()
        with allure.step("Проверка заказа в блоке 'В работе'"):
            assert feed_page.is_order_in_progress(order_id)
