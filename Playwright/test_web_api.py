from playwright.sync_api import Playwright, expect

from utils.api_base import APIUtils


def test_e2e_web_api(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #Create Order from API
    apiUtils = APIUtils()
    orderId = apiUtils.createOrder(playwright)

    #Login
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("kenton.kuzey@minuteafter.com")
    page.get_by_placeholder("enter your passsword").fill("Test123.")
    page.get_by_role("button", name="login").click()

    #Check Order ID created
    # page.locator("nav > ul > li:nth-child(3) > button").click()
    page.get_by_role("button", name="ORDERS").click()
    '''
    colValue = 0
    for index in range(page.locator("tbody > tr > th").count()):
        if page.locator("tbody > tr > th").nth(index).filter(has_text=orderId).count() > 0:
            colValue = index
            print(f"colValue {colValue}")
            break
    print(f"colValue {colValue}")

    expect(page.locator("tbody > tr > th").nth(colValue)).to_contain_text(orderId)
    expect(page.locator("tbody > tr > th").filter(has_text=orderId)).to_contain_text(orderId)

    page.locator("tbody > tr").nth(colValue).locator("td").filter(has_text="Delete").click()
    '''
    row = page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")

