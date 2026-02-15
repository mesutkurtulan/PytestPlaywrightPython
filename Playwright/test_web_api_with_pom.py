import json

import pytest
from playwright.sync_api import Playwright

from pageObjects.login_page import LoginPage
from utils.api_base_pom import APIUtils

with open("Playwright/data/credentials.json") as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data["user_credentials"]

@pytest.mark.smoke
@pytest.mark.parametrize("user_credentials", user_credentials_list)
def test_e2e_web_api(playwright:Playwright, browserInstance, user_credentials):
    user_email = user_credentials["userEmail"]
    user_password = user_credentials["userPassword"]
    apiUtils = APIUtils()
    orderId = apiUtils.createOrder(playwright, user_credentials)
    login_page = LoginPage(browserInstance)
    login_page.navigate_to_client_page()
    dashboard_page =login_page.login(user_email, user_password)
    order_history_page = dashboard_page.click_orders_button()
    order_detail_page = order_history_page.select_order(orderId)
    order_detail_page.verify_order_message()

