from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'super-secret-key-2026'

PRODUCTS = [
    {"name": "Ponni Rice", "price": 58.5, "category": "Rice", "image": "ponni.jpg", "old_price": 65, "discount": "10% OFF"},
    {"name": "Basmati Rice", "price": 102, "category": "Rice", "image": "basmati_rice.jpg", "old_price": 120, "discount": "15% OFF"},
    {"name": "Sona Masoori Rice", "price": 66.5, "category": "Rice", "image": "masoori.jpg", "old_price": 70, "discount": "5% OFF"},
    {"name": "Brown Rice", "price": 79.2, "category": "Rice", "image": "brown.jpg", "old_price": 90, "discount": "12% OFF"},
    {"name": "Seeraga Samba Rice", "price": 85.5, "category": "Rice", "image": "seera.jpeg", "old_price": 95, "discount": "10% OFF"},
    {"name": "Organic Rice", "price": 112, "category": "Rice", "image": "Organic.jpg", "old_price": 140, "discount": "20% OFF"},

    {"name": "Potato Chips", "price": 20, "category": "Snacks", "image": "chips.jpg", "old_price": 25, "discount": "20% OFF"},
    {"name": "Banana Chips", "price": 40, "category": "Snacks", "image": "banana_chips.jpg", "old_price": 50, "discount": "20% OFF"},
    {"name": "Murukku", "price": 50, "category": "Snacks", "image": "murukku.jpg", "old_price": 60, "discount": "15% OFF"},
    {"name": "Mixture", "price": 60, "category": "Snacks", "image": "mixture.jpg", "old_price": 70, "discount": "15% OFF"},
    {"name": "Biscuits", "price": 30, "category": "Snacks", "image": "biscuits.jpg", "old_price": 35, "discount": "10% OFF"},
    {"name": "Namkeen", "price": 45, "category": "Snacks", "image": "namkeen.jpg", "old_price": 55, "discount": "15% OFF"},

    {"name": "Fortune Sunflower Oil", "price": 189, "category": "Oil", "image": "fortune_oil.jpg", "old_price": 210, "discount": "10% OFF"},
    {"name": "Gold Winner Oil", "price": 198, "category": "Oil", "image": "goldwinner_oil.jpg", "old_price": 220, "discount": "10% OFF"},
    {"name": "Idhayam Gingelly Oil", "price": 299, "category": "Oil", "image": "idhayam_gingelly.jpg", "old_price": 330, "discount": "9% OFF"},
    {"name": "Saffola Gold Oil", "price": 225, "category": "Oil", "image": "saffola_oil.jpg", "old_price": 250, "discount": "10% OFF"},
    {"name": "Fortune Rice Bran Oil", "price": 215, "category": "Oil", "image": "fortune_ricebran.jpg", "old_price": 240, "discount": "10% OFF"},
    {"name": "Idhayam Groundnut Oil", "price": 305, "category": "Oil", "image": "idhayam_groundnut.jpg", "old_price": 340, "discount": "10% OFF"},
]


def get_cart_count():
    return sum(item.get('quantity', 1) for item in session.get('cart', []))


def add_to_cart_item(product_name, price):
    cart = session.get('cart', [])

    for item in cart:
        if item['name'] == product_name:
            item['quantity'] += 1
            session['cart'] = cart
            return

    cart.append({
        "name": product_name,
        "price": float(price),
        "quantity": 1
    })

    session['cart'] = cart


def get_cart_total():
    total = 0
    for item in session.get('cart', []):
        total += item['price'] * item['quantity']
    return total


@app.route('/')
def home():
    return render_template("home.html", cart_count=get_cart_count())


@app.route('/products')
def products():
    return render_template("products.html", cart_count=get_cart_count())


@app.route('/rice')
def rice():
    return render_template("rice.html", cart_count=get_cart_count())


@app.route('/snacks')
def snacks():
    return render_template("snacks.html", cart_count=get_cart_count())


@app.route('/oil')
def oil():
    return render_template("oil.html", cart_count=get_cart_count())


@app.route('/search')
def search():
    query = request.args.get("q", "").lower()

    results = []

    if query:
        for product in PRODUCTS:
            if query in product["name"].lower() or query in product["category"].lower():
                results.append(product)

    return render_template(
        "search.html",
        query=query,
        results=results,
        cart_count=get_cart_count()
    )


@app.route('/add_to_cart', methods=["POST"])
def add_to_cart():
    product = request.form.get("product")
    price = request.form.get("price")

    if product and price:
        add_to_cart_item(product, price)

    return redirect(request.referrer or url_for("home"))


@app.route('/cart')
def cart():
    return render_template(
        "cart.html",
        cart=session.get("cart", []),
        cart_count=get_cart_count(),
        cart_total=get_cart_total()
    )


# REMOVE PRODUCT
@app.route('/remove/<product_name>')
def remove(product_name):
    cart = session.get("cart", [])

    cart = [item for item in cart if item["name"] != product_name]

    session["cart"] = cart

    return redirect(url_for("cart"))


# PAYMENT PAGE
@app.route('/payment')
def payment():
    return """
    <center style='font-family:Arial;margin-top:120px'>
        <h1 style='color:green;'>✅ Payment Successful</h1>
        <h3>Thank you for shopping with RajanRadha Provision Store.</h3>
        <br>
        <a href='/' style='text-decoration:none;
        background:green;
        color:white;
        padding:12px 25px;
        border-radius:8px;'>
        Continue Shopping
        </a>
    </center>
    """


if __name__ == "__main__":
    app.run(debug=True)