import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators

class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_navigation_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open_url("/feed")
        main_page.click_constructor()
        expected_main_url = f"{main_page.base_url}/"
        with allure.step("Проверка перехода на страницу Конструктора"):
            assert main_page.wait_for_url(expected_main_url)

    @allure.title("Переход  по клику на «Лента заказов»")
    def test_navigation_to_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_order_feed()
        with allure.step("Проверка перехода на страницу /feed"):
            assert main_page.wait_for_url_contains("/feed")

    @allure.title("Открытие модального окна ингредиента")
    def test_open_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()
        with allure.step("Проверка отображения модального окна ингредиента"):
            assert main_page.find_element(MainPageLocators.MODAL_WINDOW).is_displayed()

    @allure.title("Закрытие модалки ингредиента")
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.click_ingredient()
        main_page.close_modal()
        with allure.step("Проверка закрытия модального окна ингредиента"):
            assert main_page.is_ingredient_modal_closed()

    @allure.title("Увеличение каунтера при добавлении ингредиента")
    def test_ingredient_counter_increase(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        initial_count = main_page.get_ingredient_counter()
        main_page.add_ingredient_to_order()
        main_page.wait_for_ingredient_counter_to_increase()
        new_count = main_page.get_ingredient_counter()
        with allure.step("Проверка увеличения каунтера ингредиента"):
            assert new_count > initial_count

    @allure.title("Оформление заказа залогиненным пользователем")
    def test_create_order(self, login_user):
        main_page = MainPage(login_user)
        main_page.add_ingredient_to_order()
        main_page.click_create_order()
        order_id = main_page.get_order_id_from_modal()
        with allure.step("Проверка номера заказа в модальном окне"):
            assert order_id != "9999"
