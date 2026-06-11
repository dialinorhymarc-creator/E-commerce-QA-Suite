from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url, wait_until="networkidle")

    def click_element(self, selector: str, timeout: float = 5000):
        element = self.page.locator(selector)
        element.wait_for(state="visible", timeout=timeout)
        element.click()

    def input_text(self, selector: str, text: str, timeout: float = 5000):
        element = self.page.locator(selector)
        element.wait_for(state="visible", timeout=timeout)
        element.fill(text)

    def verify_text_visible(self, text: str):
        expect(self.page.get_by_text(text)).to_be_visible()