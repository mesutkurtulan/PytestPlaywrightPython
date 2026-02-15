from playwright.sync_api import Page, expect


def test_ui_validation_dynamic(page:Page):
    # Select
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_role("link", name="ProtoCommerce").first).to_be_visible()

    expect(page.get_by_role("link", name="iphone X")).to_be_visible()
    expect(page.get_by_role("link", name="Samsung Note 8")).to_be_visible()
    expect(page.get_by_role("link", name="Nokia Edge")).to_be_visible()
    expect(page.get_by_role("link", name="Blackberry")).to_be_visible()

    page.locator("app-card").filter(has_text="iphone X").get_by_role("button", name="Add").click()
    page.locator("app-card").filter(has_text="Nokia Edge").get_by_role("button", name="Add").click()

    expect(page.get_by_text("Checkout")).to_be_visible()
    page.get_by_text("Checkout").click()

    expect(page.locator(".media-body")).to_have_count(2)

def test_child_window_handle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newPage:
        page.locator(".blinkingText").click()
        documentsRequestPage = newPage.value

        expect(documentsRequestPage.get_by_text("Documents request")).to_be_visible()
        emailText = documentsRequestPage.locator(".red").text_content()
        emailTextList = emailText.split(" ")
        for text in emailTextList:
            if text.__contains__("@"):
                emailText = text

        print(emailText)
        email = documentsRequestPage.locator(".red > strong > a").text_content()
        print(email)

        assert emailText == email

