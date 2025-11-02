from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from config import Config
from models import db, Category, Product, Order, OrderItem, User
from decimal import Decimal
from werkzeug.security import generate_password_hash, check_password_hash

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.secret_key = app.config['SECRET_KEY']
    db.init_app(app)
    with app.app_context():
        pass
    return app

app = create_app()

# ---------- Landing page ----------
@app.route('/')
def home():
    return render_template('home.html')

# ---------- Shop (antes index) ----------
@app.route('/tienda')
def shop():
    categories = Category.query.order_by(Category.name).all()
    products = Product.query.order_by(Product.id.desc()).limit(12).all()
    return render_template('index.html', categories=categories, products=products)

# ---------- API: productos ----------
@app.route('/api/products')
def api_products():
    slug = request.args.get('category')
    q = Product.query
    if slug:
        cat = Category.query.filter_by(slug=slug).first()
        if cat:
            q = q.filter_by(category_id=cat.id)
        else:
            q = q.filter_by(id=-1)
    products = q.order_by(Product.id.desc()).all()
    def serialize(p):
        return {
            "id": p.id,
            "title": p.title,
            "author": p.author,
            "price": float(p.price or 0),
            "image_url": p.image_url,
            "category_id": p.category_id
        }
    return jsonify([serialize(p) for p in products])

# ---------- Cart ----------
def _get_cart():
    cart = session.get('cart', {})
    # normalize keys to str
    session['cart'] = {str(k): int(v) for k,v in cart.items()}
    return session['cart']

@app.route('/api/cart/add', methods=['POST'])
def api_cart_add():
    data = request.get_json() or {}
    pid = str(data.get('product_id'))
    qty = int(data.get('quantity', 1))
    cart = _get_cart()
    cart[pid] = cart.get(pid, 0) + qty
    session['cart'] = cart
    return jsonify({"ok": True, "cart": cart})

@app.route('/cart')
def cart_view():
    cart = _get_cart()
    ids = [int(k) for k in cart.keys()]
    products = Product.query.filter(Product.id.in_(ids)).all() if ids else []
    by_id = {p.id: p for p in products}
    items = []
    total = Decimal('0.00')
    for pid, qty in cart.items():
        p = by_id.get(int(pid))
        if not p: 
            continue
        subtotal = Decimal(p.price) * qty
        items.append({"product": p, "qty": qty, "subtotal": subtotal})
        total += subtotal
    return render_template('cart.html', items=items, total=total)

@app.route('/checkout', methods=['POST'])
def checkout():
    name = request.form.get('name')
    email = request.form.get('email')
    cart = _get_cart()
    ids = [int(k) for k in cart.keys()]
    products = Product.query.filter(Product.id.in_(ids)).all() if ids else []
    by_id = {p.id: p for p in products}
    order = Order(user_id=session.get('user_id'), total=0, customer_name=name, customer_email=email)
    db.session.add(order)
    db.session.flush()
    total = Decimal('0.00')
    for pid, qty in cart.items():
        p = by_id.get(int(pid))
        if p:
            subtotal = Decimal(p.price) * qty
            total += subtotal
            db.session.add(OrderItem(order_id=order.id, product_id=p.id, quantity=qty, unit_price=p.price))
    order.total = total
    db.session.commit()
    session['cart'] = {}
    return render_template('checkout.html', order=order)

# ---------- Auth ----------
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email','').strip().lower()
        password = request.form.get('password','')
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['user_name'] = user.name
            return redirect(url_for('shop'))
        flash('Credenciales inválidas', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name','').strip()
        email = request.form.get('email','').strip().lower()
        password = request.form.get('password','')
        if not name or not email or not password:
            flash('Completa todos los campos', 'error')
            return render_template('register.html')
        if User.query.filter_by(email=email).first():
            flash('Ese correo ya está registrado', 'error')
            return render_template('register.html')
        user = User(name=name, email=email, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        flash('Cuenta creada. Inicia sesión.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/forgot')
def forgot():
    # Solo vista informativa por ahora
    return render_template('forgot.html')

if __name__ == '__main__':
    app.run(debug=True)
