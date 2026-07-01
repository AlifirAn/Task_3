import pytest
from selenium import webdriver
import requests
import random
import allure

BASE_URL = "https://qa-stellarburgers.education-services.ru"

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
    
    driver.maximize_window() 

    driver.implicitly_wait(5)
    
    yield driver
    driver.quit()

@pytest.fixture
def login_user(driver):
    unique_num = random.randint(100000, 999999)
    email = f"tester_user_{unique_num}@yandex.ru"
    password = f"pass_{unique_num}"
    name = f"Tester_{unique_num}"
    
    payload = {
        "email": email,
        "password": password,
        "name": name
    }

    with allure.step("Регистрация пользователя в предусловии"):
        register_response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
        assert register_response.status_code == 200, "Не удалось зарегистрировать пользователя через API в предусловии"

    with allure.step("Логин пользователя и получение токена в предусловии"):
        login_payload = {"email": email, "password": password}
        login_response = requests.post(f"{BASE_URL}/api/auth/login", json=login_payload)
        assert login_response.status_code == 200, "Не удалось авторизоваться через API в предусловии"
    
    response_data = login_response.json()
    access_token = response_data.get("accessToken")   
    refresh_token = response_data.get("refreshToken")

    driver.get(BASE_URL)
    
    driver.execute_script(f"window.localStorage.setItem('accessToken', '{access_token}');")
    driver.execute_script(f"window.localStorage.setItem('refreshToken', '{refresh_token}');")
    
    driver.refresh()
    yield driver

    # ОЧИСТКА: Удаляем созданного пользователя после теста
    headers = {"Authorization": access_token}
    delete_response = requests.delete(f"{BASE_URL}/api/auth/user", headers=headers)
    assert delete_response.status_code == 202, f"Ошибка удаления пользователя: {delete_response.status_code}"
