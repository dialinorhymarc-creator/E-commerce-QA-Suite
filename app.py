from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Mock Database / State para sa Wholesale Pricing Tiers
PRODUCTS = [
    {"id": 1, "name": "BLACK TEO PRIME", "price": 100.0},
    {"id": 2, "name": "BLACK V2 JUICE", "price": 150.0}
]

# 1. Main Marketplace Page (/)
@app.route("/")
def index():
    return render_template_string("""
        <h1>E-Commerce Marketplace</h1>
        <div class="dynamic-ads-banner" style="background: yellow; padding: 10px;">
            🔥 FLASH SALE! 10% OFF ON SELECTED ITEMS! 🔥
        </div>
        <p>Welcome to the Valenzuela & QC Digital Marketplace.</p>
    """)

# 2. Cart Page (/cart)
@app.route("/cart")
def cart_page():
    return render_template_string("""
        <h1>Your Shopping Cart</h1>
        <div class="dynamic-ads-banner" style="background: lightblue; padding: 10px;">
            🚚 Free Shipping for orders within Metro Manila!
        </div>
        <div id="cart-items">
            <p>1x BLACK TEO PRIME - P100.00</p>
        </div>
    """)

# 3. Checkout Page (/checkout)
@app.route("/checkout")
def checkout_page():
    return render_template_string("""
        <h1>Checkout Form</h1>
        <form action="#" method="POST">
            <label>Email:</label><br>
            <input type="text" id="email" name="email"><br>
            <label>Postal Code:</label><br>
            <input type="text" id="zip" name="zip"><br>
            <label>Phone:</label><br>
            <input type="text" id="phone" name="phone"><br>
            <button type="submit">Place Order</button>
        </form>
    """)

# 4. API Authentication Endpoint (/api/v1/auth/login)
# Ito 'yung nag-Method Not Allowed (405) kanina dahil naghahanap ng POST request ang tests mo
@app.route("/api/v1/auth/login", methods=["POST"])
def api_login():
    # Tumatanggap ng JSON o Form data
    data = request.json if request.is_json else request.form
    username = data.get("username")
    password = data.get("password")
    
    if username == "test_engineering_user" and password == "SecurePassword123":
        return jsonify({"authenticated": True, "token": "mock-jwt-token-12345"}), 200
    return jsonify({"error": "Unauthorized"}), 401

if __name__ == "__main__":
    # Patatakbuhin natin ito sa Port 3000 gaya ng base-url mo
    app.run(host="127.0.0.1", port=3000, debug=True)