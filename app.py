
from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    redirect,
    url_for,
    session
)
import os
import uuid


app = Flask(__name__)

# Application configuration
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

# For the POC, this has a development fallback.
# Configure a strong FLASK_SECRET_KEY before production use.
app.secret_key = os.getenv(
    "FLASK_SECRET_KEY",
    "cloudmart-development-only-change-me"
)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=True
)


# -----------------------------------------
# PRODUCT CATALOGUE
# -----------------------------------------

PRODUCTS = [
    {
        "id": 1,
        "name": "MacBook Air",
        "category": "Laptops",
        "description": "Lightweight laptop for work and productivity.",
        "price": 89999,
        "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600"
    },
    {
        "id": 2,
        "name": "iPhone",
        "category": "Phones",
        "description": "A powerful smartphone for everyday use.",
        "price": 69999,
        "image_url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600"
    },
    {
        "id": 3,
        "name": "Wireless Headphones",
        "category": "Audio",
        "description": "Enjoy immersive sound and wireless freedom.",
        "price": 4999,
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600"
    },
    {
        "id": 4,
        "name": "Smart Watch",
        "category": "Accessories",
        "description": "Track your activities and stay connected.",
        "price": 7999,
        "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600"
    },
    {
        "id": 5,
        "name": "Mechanical Keyboard",
        "category": "Accessories",
        "description": "A comfortable keyboard for work and gaming.",
        "price": 3499,
        "image_url": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600"
    },
    {
        "id": 6,
        "name": "Wireless Mouse",
        "category": "Accessories",
        "description": "Precise control with a clean wireless design.",
        "price": 1499,
        "image_url": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=600"
    }
]


# -----------------------------------------
# HELPER FUNCTIONS
# -----------------------------------------

def get_product(product_id):
    """Find a product using its ID."""
    return next(
        (product for product in PRODUCTS
         if product["id"] == product_id),
        None
    )


def get_cart():
    """Get the current visitor's cart."""
    return session.get("cart", {})


def get_cart_count():
    """Calculate the total quantity of cart items."""
    return sum(get_cart().values())


def get_cart_details():
    """Build detailed cart information."""
    cart_items = []
    subtotal = 0

    for product_id, quantity in get_cart().items():

        product = get_product(int(product_id))

        if product:
            item_total = product["price"] * quantity

            cart_items.append({
                **product,
                "quantity": quantity,
                "item_total": item_total
            })

            subtotal += item_total

    return cart_items, subtotal


# -----------------------------------------
# HOME PAGE
# -----------------------------------------

@app.route("/")
def home():

    categories = sorted({
        product["category"] for product in PRODUCTS
    })

    return render_template(
        "index.html",
        products=PRODUCTS,
        categories=categories,
        cart_count=get_cart_count(),
        app_version=APP_VERSION
    )


# -----------------------------------------
# PRODUCT API
# -----------------------------------------

@app.route("/api/products", methods=["GET"])
def products_api():

    return jsonify({
        "products": PRODUCTS,
        "total": len(PRODUCTS)
    }), 200


# -----------------------------------------
# ADD TO CART API
# -----------------------------------------

@app.route("/api/cart/add", methods=["POST"])
def add_to_cart():

    data = request.get_json(silent=True) or {}

    try:
        product_id = int(data.get("product_id", 0))
        quantity = int(data.get("quantity", 1))
    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid product ID or quantity"
        }), 400

    product = get_product(product_id)

    if not product:
        return jsonify({
            "error": "Product not found"
        }), 404

    if quantity < 1 or quantity > 99:
        return jsonify({
            "error": "Quantity must be between 1 and 99"
        }), 400

    cart = get_cart()

    current_quantity = cart.get(str(product_id), 0)

    if current_quantity + quantity > 99:
        return jsonify({
            "error": "Maximum quantity per product is 99"
        }), 400

    cart[str(product_id)] = current_quantity + quantity

    session["cart"] = cart
    session.modified = True

    return jsonify({
        "message": "Product added successfully",
        "cart_count": get_cart_count()
    }), 200


# -----------------------------------------
# CART API
# -----------------------------------------

@app.route("/api/cart", methods=["GET"])
def cart_api():

    cart_items, subtotal = get_cart_details()

    return jsonify({
        "items": cart_items,
        "cart_count": get_cart_count(),
        "subtotal": subtotal
    }), 200


# -----------------------------------------
# UPDATE CART QUANTITY API
# -----------------------------------------

@app.route("/api/cart/update", methods=["POST"])
def update_cart():

    data = request.get_json(silent=True) or {}

    try:
        product_id = int(data.get("product_id", 0))
        quantity = int(data.get("quantity", 0))
    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid product ID or quantity"
        }), 400

    if not get_product(product_id):
        return jsonify({
            "error": "Product not found"
        }), 404

    cart = get_cart()

    if str(product_id) not in cart:
        return jsonify({
            "error": "Product is not in your cart"
        }), 404

    if quantity < 1 or quantity > 99:
        return jsonify({
            "error": "Quantity must be between 1 and 99"
        }), 400

    cart[str(product_id)] = quantity

    session["cart"] = cart
    session.modified = True

    return jsonify({
        "message": "Cart updated",
        "cart_count": get_cart_count()
    }), 200


# -----------------------------------------
# REMOVE CART ITEM API
# -----------------------------------------

@app.route("/api/cart/remove", methods=["POST"])
def remove_from_cart():

    data = request.get_json(silent=True) or {}

    try:
        product_id = int(data.get("product_id", 0))
    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid product ID"
        }), 400

    cart = get_cart()

    if str(product_id) not in cart:
        return jsonify({
            "error": "Product is not in your cart"
        }), 404

    cart.pop(str(product_id))

    session["cart"] = cart
    session.modified = True

    return jsonify({
        "message": "Product removed",
        "cart_count": get_cart_count()
    }), 200


# -----------------------------------------
# SHOPPING CART PAGE
# -----------------------------------------

@app.route("/cart")
def cart_page():

    cart_items, subtotal = get_cart_details()

    return render_template(
        "cart.html",
        cart_items=cart_items,
        subtotal=subtotal,
        cart_count=get_cart_count(),
        app_version=APP_VERSION
    )


# -----------------------------------------
# CHECKOUT
# -----------------------------------------

@app.route("/checkout", methods=["POST"])
def checkout():

    cart_items, subtotal = get_cart_details()

    if not cart_items:
        return redirect(url_for("cart_page"))

    order = {
        "order_id": str(uuid.uuid4())[:8].upper(),
        "items": cart_items,
        "subtotal": subtotal,
        "item_count": get_cart_count()
    }

    session["last_order"] = order
    session["cart"] = {}
    session.modified = True

    return redirect(url_for("order_success"))


# -----------------------------------------
# ORDER CONFIRMATION PAGE
# -----------------------------------------

@app.route("/success")
def order_success():

    order = session.pop("last_order", None)

    if not order:
        return redirect(url_for("home"))

    return render_template(
        "success.html",
        order=order,
        app_version=APP_VERSION
    )


# -----------------------------------------
# HEALTH CHECK
# -----------------------------------------

@app.route("/health")
def health():

    return jsonify({
        "status": "UP",
        "application": "gcp-github-actions-cicd-demo",
        "version": APP_VERSION
    }), 200


# -----------------------------------------
# APPLICATION VERSION
# -----------------------------------------

@app.route("/version")
def version():

    return jsonify({
        "version": APP_VERSION
    }), 200


# -----------------------------------------
# LOCAL DEVELOPMENT
# -----------------------------------------

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 8080))

    app.run(
        host="0.0.0.0",
        port=port
    )
