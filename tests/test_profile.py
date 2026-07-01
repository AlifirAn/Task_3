import allure
from pages.main_page import MainPage
from pages.profile_page import ProfilePage

class TestProfile:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_navigation_to_profile(self, login_user):
        main_page = MainPage(login_user)
        main_page.click_personal_account()

        with allure.step("Проверка перехода на страницу /account/profile"):
            assert main_page.wait_for_url_contains("/account/profile")

    @allure.title("Переход в раздел «История заказов»")
    def test_navigation_to_order_history(self, login_user):
        profile_page = ProfilePage(login_user)
        profile_page.open_with_click()
        profile_page.click_order_history()

        with allure.step("Проверка перехода на страницу /account/order-history"):
            assert profile_page.wait_for_url_contains("/account/order-history")

    @allure.title("Выход из аккаунта")
    def test_logout(self, login_user):
        profile_page = ProfilePage(login_user)
        profile_page.open_with_click()
        profile_page.click_logout()

        with allure.step("Проверка перехода на страницу /login"):
            assert profile_page.wait_for_url_contains("/login")
