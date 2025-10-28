from flask import Flask, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://admin:password@database-1.cfgo4uqya5so.us-east-2.rds.amazonaws.com/databaseaws'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key'

# Initialize database
db = SQLAlchemy(app)

# Define Product model
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(80), unique=True, nullable=False)
    price = db.Column(db.Float(precision=2), unique=True, nullable=False)

    def __repr__(self):
        return f"<Product {self.product_name}>"

# Create tables
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/add-product/<string:product_name>/<float:price>')
def add_product(product_name, price):
    if not product_name or not price:
        flash('Both product name and price are required!', 'error')
        return redirect(url_for('index'))

    new_product = Product(product_name=product_name, price=price)

    try:
        db.session.add(new_product)
        db.session.commit()
        flash(f'Product {product_name} added successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error adding user: {str(e)}', 'error')

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)