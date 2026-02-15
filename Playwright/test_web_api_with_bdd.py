import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pageObjects.login_page import LoginPage
from utils.api_base_pom import APIUtils

scenarios('features/orders.feature')
@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('User place the item order with {username} and {password}'))
def place_order(playwright, username, password, shared_data):
    user_credentials = {}
    user_credentials["userEmail"] = username
    user_credentials["userPassword"] = password
    apiUtils = APIUtils()
    orderId = apiUtils.createOrder(playwright, user_credentials)
    shared_data['orderId'] = orderId

@given('User is on the landing page')
def user_is_on_landing_page(browserInstance, shared_data):
    login_page = LoginPage(browserInstance)
    login_page.navigate_to_client_page()
    shared_data['login_page'] = login_page

@when(parsers.parse('User login to portal with {username} and {password}'))
def user_login(username, password, shared_data):
    login_page = shared_data['login_page']
    dashboard_page = login_page.login(username, password)
    shared_data['dashboard_page'] = dashboard_page

@when('User navigate to orders page')
def user_navigate_to_orders_page(shared_data):
    dashboard_page = shared_data['dashboard_page']
    order_history_page = dashboard_page.click_orders_button()
    shared_data['order_history_page'] = order_history_page

@when('User select the orderId')
def user_select_order_id(shared_data):
    order_history_page = shared_data['order_history_page']
    order_id = shared_data['orderId']
    order_detail_page = order_history_page.select_order(order_id)
    shared_data['order_detail_page'] = order_detail_page

@then('User see order message is successfully displayed')
def user_see_order_message(shared_data):
    order_detail_page = shared_data['order_detail_page']
    order_detail_page.verify_order_message()