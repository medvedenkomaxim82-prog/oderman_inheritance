from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/menu")
def menu():
    pizzas = [
        {"name": "Маргарита", "ingredients": "Томатний соус, моцарела, базилік", "price": "160 грн"},
        {"name": "Пепероні", "ingredients": "Моцарела, пепероні, соус", "price": "180 грн"},
        {"name": "Гавайська", "ingredients": "Шинка, ананас, моцарела", "price": "185 грн"}
    ]
    return render_template("menu.html", pizzas=pizzas)

if __name__ == "__main__":
    app.run(debug=True)
