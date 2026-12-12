from flask import Flask, render_template,redirect,request,url_for
from services.api import desc
from flask_sqlalchemy import SQLAlchemy
print("hello")
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///watchlist.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
class Watchlist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Float)
with app.app_context():
    db.create_all()
@app.route('/',methods=["POST","GET"])
def home():
    if request.method=="POST":
        title=request.form.get("title")
        data=desc(title)
        return render_template("search.html",show=data)
    shows = Watchlist.query.all()
    return render_template('home.html',shows=shows)
@app.route("/add-to-watchlist", methods=["POST"])
def add_to_watchlist():
    title = request.form.get("title")
    status = request.form.get("status")
    rating = request.form.get("rating")
    show = Watchlist(
        title=title,
        status=status,
        rating=rating
    )
    db.session.add(show)
    db.session.commit()
    return redirect(url_for("home"))
if __name__ == '__main__':
    app.run(debug=True)
