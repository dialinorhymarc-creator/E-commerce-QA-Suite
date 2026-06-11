import pytest
from pages.marketplace_page import MarketplacePage
from pages.cart_page import CartPage

@pytest.mark.parametrize("quantity, expected_discount", [
    (2, 0.0),    # Tier 1: Retail
    (6, 0.10),   # Tier 2: 10% wholesale discount
    (12, 0.20)   # Tier 3: 20% bulk tier
])
def test_wholesale_pricing_tiers(page, quantity, expected_discount):
    marketplace = MarketplacePage(page)
    cart = CartPage(page)
    
    # TAMA: Relative path na ang ginamit natin imbes na mock-marketplace.com
    marketplace.navigate("/")
    
    # Dito ilalagay ang mga susunod na automation steps mo
    # Halimbawa:
    # marketplace.add_to_cart("item_id", quantity)
    # assert cart.get_discount() == expected_discount