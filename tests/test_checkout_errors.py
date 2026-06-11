import pytest
from pages.checkout_page import CheckoutPage

@pytest.mark.parametrize("invalid_input, error_field, expected_error", [
    ({"email": "bad_email.com"}, "email", "Invalid email address format"),
    ({"zip": "ABC"}, "zip", "Postal code must be numeric"),
    ({"phone": "123"}, "phone", "Phone number must be at least 10 digits")
])
def test_checkout_form_boundary_errors(page, invalid_input, error_field, expected_error):
    checkout = CheckoutPage(page)
    
    checkout.navigate("/checkout")
    
    