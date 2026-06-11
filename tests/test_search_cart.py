import pytest  # <--- Siguraduhing nandoon ito sa pinaka-itaas!

def test_cart_visual_layout(authenticated_page):
    """
    Captures a screenshot of the cart page and compares it against a baseline image.
    Bypasses dynamic shifting banners using masking.
    """
    authenticated_page.goto("http://127.0.0.1:3000/cart")
    authenticated_page.wait_for_load_state("networkidle")
    
    # Kukuha ng actual screenshot habang naka-mask ang ads banner
    actual_screenshot = authenticated_page.screenshot(
        mask=[authenticated_page.locator(".dynamic-ads-banner")]
    )
    
    # Basahin ang iyong baseline image
    import os
    baseline_path = "tests/cart-page-baseline.png"
    
    if not os.path.exists(baseline_path):
        # Kung wala pang baseline, i-save ito bilang baseline para sa susunod na mga test
        os.makedirs(os.path.dirname(baseline_path), exist_ok=True)
        with open(baseline_path, "wb") as f:
            f.write(actual_screenshot)
        pytest.skip("Baseline image created. Re-run the test to compare.") # Gagana na ito ngayon!
        
    with open(baseline_path, "rb") as f:
        baseline_screenshot = f.read()
        
    assert actual_screenshot == baseline_screenshot, "Visual mismatch detected on the cart page!"