from flask import Flask
from flask_sqlalchemy import SQLAlchemy
db=SQLAlchemy()
def createapp():
    app=Flask(__name__)
    app.config['SECRET_key']="shhh"
    app.config['SQLALCHEMY_DATABASE_URI']='sqllite:///site.db'
    db.__init__(app)
    return app