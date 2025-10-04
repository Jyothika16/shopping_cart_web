from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ===== Predefined Products =====
products = [
    {"id": 1, "name": "Laptop", "price": 45000},
    {"id": 2, "name": "Smartphone", "price": 15000},
    {"id": 3, "name": "Headphones", "price": 2000},
    {"id": 4, "name": "Keyboard", "price": 1200},
    {"id": 5, "name": "Mouse", "price": 800},
    {"id": 6, "name": "Charger", "price": 500},
    {"id": 7, "name": "USB Cable", "price": 300},
    {"id": 8, "name": "Backpack", "price": 2500}
]

cart = []


# ===== Homepage (View Products) =====
@app.route('/')
def index():
    return render_template('index.html', products=products)


# ===== Add to Cart =====
@app.route('/add', methods=['POST'])
def add_to_cart():
    product_id = int(request.form['product_id'])
    quantity = int(request.form['quantity'])
    for item in cart:
        if item['id'] == product_id:
            item['quantity'] += quantity
            break
    else:
        for p in products:
            if p['id'] == product_id:
                cart.append({
                    "id": p['id'],
                    "name": p['name'],
                    "price": p['price'],
                    "quantity": quantity
                })
    return redirect(url_for('view_cart'))


# ===== View Cart =====
@app.route('/cart')
def view_cart():
    total = sum(item['price'] * item['quantity'] for item in cart)
    return render_template('cart.html', cart=cart, total=total)


# ===== Update Cart =====
@app.route('/update', methods=['POST'])
def update_cart():
    product_id = int(request.form['product_id'])
    quantity = int(request.form['quantity'])
    for item in cart:
        if item['id'] == product_id:
            item['quantity'] = quantity
    return redirect(url_for('view_cart'))


# ===== Remove from Cart =====
@app.route('/remove/<int:product_id>')
def remove_from_cart(product_id):
    global cart
    cart = [item for item in cart if item['id'] != product_id]
    return redirect(url_for('view_cart'))


# ===== Checkout =====
@app.route('/checkout')
def checkout():
    total = sum(item['price'] * item['quantity'] for item in cart)
    cart.clear()
    return render_template('checkout.html', total=total)


# ===== Exit Application =====
@app.route('/exit')
def exit_app():
    return "<h2>Thank you for using the Shopping Cart!</h2><p>You can now close this tab.</p>"


if __name__ == '__main__':
    app.run(debug=True)
