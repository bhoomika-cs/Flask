from flask import Flask, render_template

app = Flask(__name__)

@app.route("/") 
@app.route('/home') #a decorator 
def home_page():
    return render_template('home.html')

@app.route('/market')
def market_page():
    items = [
        {'id': 1, 'name': 'phone', 'barcode': '89321229987', 'price' : 500},
        {'id': 2, 'name': 'laptop', 'barcode': '123985473165', 'price' : 500},
        {'id': 3, 'name': 'keyboard', 'barcode': '231985127446', 'price' : 500}
    ]
    return render_template('market.html', items = items)