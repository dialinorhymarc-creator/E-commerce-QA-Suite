from pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.subtotal_element = ".cart-subtotal"  # Baguhin ang selector base sa totoong site mo

    def navigate_to_cart(self):
        # Imbes na hardcoded URL, gumamit ng relative path
        self.page.goto("/cart", wait_until="networkidle")

    def get_subtotal(self) -> float:
        self.page.locator(self.subtotal_element).wait_for(state="visible")
        text_price = self.page.locator(self.subtotal_element).inner_text()
        # Tinatanggal ang dollar sign o commas para maging float number
        return float(text_price.replace("$", "").replace(",", "").strip())