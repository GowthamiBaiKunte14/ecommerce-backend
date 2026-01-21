from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = [

    {"id":1,"name":"Winter Hoodie","price":999,"category":"hoodie","image":"images/hoodie.jpg"},
    {"id":2,"name":"Zipper Hoodie","price":1199,"category":"hoodie","image":"images/hoodie2.jpg"},
    {"id":3,"name":"Oversized Hoodie","price":1399,"category":"hoodie","image":"images/hoodie3.jpg"},

    {"id":4,"name":"Casual Shirt","price":799,"category":"shirt","image":"images/shirt.jpg"},
    {"id":5,"name":"Formal Shirt","price":999,"category":"shirt","image":"images/shirt2.jpg"},
    {"id":6,"name":"Denim Shirt","price":1199,"category":"shirt","image":"images/shirt3.jpg"},

    {"id":7,"name":"Silk Saree","price":1499,"category":"saree","image":"images/saree.jpg"},
    {"id":8,"name":"Cotton Saree","price":1299,"category":"saree","image":"images/saree2.jpg"},
    {"id":9,"name":"Designer Saree","price":1999,"category":"saree","image":"images/saree3.jpg"},

    {"id":10,"name":"Designer Kurti","price":1199,"category":"kurti","image":"images/kurti.jpg"},
    {"id":11,"name":"Anarkali Kurti","price":1499,"category":"kurti","image":"images/kurti2.jpg"},
    {"id":12,"name":"Printed Kurti","price":999,"category":"kurti","image":"images/kurti3.jpg"},

    {"id":13,"name":"Wedding Lehenga","price":2999,"category":"lehenga","image":"images/lehenga.jpg"},
    {"id":14,"name":"Party Lehenga","price":2599,"category":"lehenga","image":"images/lehenga2.jpg"},
    {"id":15,"name":"Bridal Lehenga","price":3999,"category":"lehenga","image":"images/lehenga3.jpg"}

]

orders = []


@app.route("/")
def home():
    return "Flask Ecommerce Backend Running"


@app.route("/api/products", methods=["GET"])
def get_products():
    return jsonify(products)


@app.route("/api/order", methods=["POST"])
def place_order():

    data = request.json

    if not data:
        return jsonify({"error": "No data received"}), 400

    orders.append(data)

    return jsonify({
        "message": "Order placed successfully",
        "order_id": len(orders)
    }), 201


@app.route("/api/orders", methods=["GET"])
def get_orders():
    return jsonify(orders)


if __name__ == "__main__":
    app.run(debug=True)

