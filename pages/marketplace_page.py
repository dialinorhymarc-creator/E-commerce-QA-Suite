from pages.base_page import BasePage

class MarketplacePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.search_input = "input[placeholder='Search products...']"
        self.product_card = ".product-layout"
        self.quantity_input = "input[name='quantity']"
        self.add_to_cart_btn = "#button-cart"

    def search_and_select_product(self, product_name: str):
        self.input_text(self.search_input, product_name)
        self.page.keyboard.press("Enter")
        self.click_element(f"text={product_name}")

    def add_bulk_items(self, quantity: int):
        self.input_text(self.quantity_input, str(quantity))
        self.click_element(self.add_to_cart_btn)