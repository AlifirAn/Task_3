import allure
from pages.base_page import BasePage
from locators.locators import MainPageLocators



class MainPage(BasePage):

    @allure.step("Открыть главную страницу(Конструктор)")
    def open(self):
        self.open_url("/")

    @allure.step("Клик по кнопке 'Личный Кабинет'")
    def click_personal_account(self):
        self.click(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Клик по кнопке 'Конструктор'")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке 'Лента Заказов'")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик на ингредиент для открытия модалки")
    def click_ingredient(self):
        self.click(MainPageLocators.INGREDIENT_BUN)

    @allure.step("Закрыть модальное окно крестиком")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Перетаскивание ингредиента в заказ")
    def add_ingredient_to_order(self):
        source = self.find_element(MainPageLocators.INGREDIENT_BUN)
        target = self.find_element(MainPageLocators.BURGER_CONSTRUCTOR_ZONE)
        
        # Скрипт, который принудительно активирует HTML5 события перетаскивания (применен из-за проблем перетаскивания в Firefox)
        js_drag_drop = """
        var src = arguments[0], tgt = arguments[1];
        var dataTransfer = new DataTransfer();
        
        function emit(target, type) {
            var evt = document.createEvent('CustomEvent');
            evt.initCustomEvent(type, true, true, null);
            evt.dataTransfer = dataTransfer;
            target.dispatchEvent(evt);
        }
        
        emit(src, 'dragstart');
        emit(tgt, 'dragenter');
        emit(tgt, 'dragover');
        emit(tgt, 'drop');
        emit(src, 'dragend');
        """
        self.driver.execute_script(js_drag_drop, source, target)

    @allure.step("Получение значения каунтера ингредиента")
    def get_ingredient_counter(self):
        try:
            element = self.find_element(MainPageLocators.INGREDIENT_COUNTER, time=2)
            text_val = element.text.strip()
            return int(text_val) if text_val else 0
        except:
            return 0
        
    @allure.step("Ожидание изменения каунтера")
    def wait_for_ingredient_counter_to_increase(self, time_out=5):
        self.wait_for_counter_to_increase(MainPageLocators.INGREDIENT_COUNTER, time_out)

    @allure.step("Клик по кнопке 'Оформить заказ'")
    def click_create_order(self):
        self.click(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step("Получение номера созданного заказа из модалки")
    def get_order_id_from_modal(self, time_out=15):
        self.wait_for_text_to_change(MainPageLocators.ORDER_ID_MODAL, old_text="9999", time_out=time_out)
        return self.find_element(MainPageLocators.ORDER_ID_MODAL).text.strip()
    
    @allure.step("Проверка, что модальное окно ингредиента закрылось")
    def is_ingredient_modal_closed(self):
        return self.wait_for_element_to_disappear(MainPageLocators.MODAL_WINDOW)
