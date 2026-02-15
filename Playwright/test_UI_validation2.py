from playwright.sync_api import Page, expect


def test_visible_hidden_checks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Type to Select Countries")).to_be_visible()
    expect(page.get_by_placeholder("Enter Your Name")).to_be_visible()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name = "Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).not_to_be_visible()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()
    page.get_by_role("button", name="Show").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    expect(page.get_by_placeholder("Hide/Show Example")).not_to_be_hidden()

def test_alert_checks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.on("dialog", lambda dialog:dialog.accept())
    page.get_by_role("button", name="Alert").click()
    page.get_by_role("button", name="Confirm").click()

def test_iframe_checks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    frame = page.frame_locator("#courses-iframe")
    frame.get_by_role("link", name="All Access plan").click()
    expect(frame.locator("body")).to_contain_text("Happy Subscibers")

def test_tables_checks(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            colValue = index
            print(f"colValue {colValue}")
            break

    riceRow = page.locator("tr").filter(has_text="Rice")
    print(riceRow.locator("td").nth(colValue).text_content())
    expect(riceRow.locator("td").nth(colValue)).to_contain_text("37")


def test_mouse_hover_checks(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.get_by_role("button", name="Mouse Hover").hover()
    page.get_by_role("link", name="Top").click()
