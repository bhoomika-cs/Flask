from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///C:/Users/Vishal/FlaskMarket/market/instance/maket.db'
app.config['SECRET_KEY'] = '323ae4a6ff6bafd71568c5c1'
db = SQLAlchemy(app)

from market import routes