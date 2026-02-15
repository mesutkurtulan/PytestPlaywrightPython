from playwright.sync_api import Page, expect, Playwright

from utils.api_base import APIUtils

emptyOrderHistoryJson = {"data":[],"message":"No Orders"}

def intercept_response(route):
    route.fulfill(json=emptyOrderHistoryJson)

def intercept_request(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6711e249ae2afd4c0b9f6fb0")

def test_network_api(page: Page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("kenton.kuzey@minuteafter.com")
    page.get_by_placeholder("enter your passsword").fill("Test123.")
    page.get_by_role("button", name="login").click()

    page.get_by_role("button", name="ORDERS").click()
    expect(page.locator(".mt-4")).to_contain_text("You have No Orders to show at this time. Please Visit Back Us")

def test_network_api2(page: Page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)
    page.get_by_placeholder("email@example.com").fill("kenton.kuzey@minuteafter.com")
    page.get_by_placeholder("enter your passsword").fill("Test123.")
    page.get_by_role("button", name="login").click()

    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="View").first.click()
    expect(page.locator(".blink_me")).to_contain_text("You are not authorize to view this order")

def test_session_storeage(playwright: Playwright):
    api_utils = APIUtils()
    token = api_utils.login(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.add_init_script(f"""localStorage.setItem("token", '{token}');""")
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()

