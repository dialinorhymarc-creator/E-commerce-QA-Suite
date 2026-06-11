from pages.base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Selectors for the form fields
        self.first_name_input = "input[name='firstname']"
        self.last_name_input = "input[name='lastname']"
        self.email_input = "input[name='email']"
        self.zip_input = "input[name='postcode']"
        self.phone_input = "input[name='telephone']"
        self.continue_btn = "input[value='Continue']"

    def fill_billing_form(self, first_name, last_name, email, zip_code, phone):
        self.input_text(self.first_name_input, first_name)
        self.input_text(self.last_name_input, last_name)
        self.input_text(self.email_input, email)
        self.input_text(self.zip_input, zip_code)
        self.input_text(self.phone_input, phone)

    def submit_checkout(self):
        self.click_element(self.continue_btn)

    def get_field_error_message(self, field_name: str) -> str:
        """
        Dynamically locates the validation error message next to the target field.
        Adjust the selector pattern to match your target site's DOM structure.
        """
        error_locator = self.page.locator(f"input[name='{field_name}'] + .text-danger")
        error_locator.wait_for(state="visible", timeout=3000)
        return error_locator.inner_text().strip()