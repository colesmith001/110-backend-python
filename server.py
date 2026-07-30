from flask import Flask, jsonify , request
import uuid


app = Flask(__name__)

@app.route("/home", methods=["GET"])
def home():
  return {"message": "welcome to Flask, ch 68"}


@app.route("/greet-students", methods=["GET"])
def say_hi():
  return {"message":"Hello Students"}


#GET ch68 

@app.route("/cohort68", methods=["GET"])
def get_students_68():
  student_list = ["cole","shea","courtney","titan","adam","leo",]
  return student_list

#GET /courseinfo

@app.route("/courseinfo", methods=["GET"])
def get_course_info():
  course_information = {
  "title": "intro to web api",
  "duration": "4 sessions",
  "level": "beginner"
  }
  return course_information







@app.route("/api/coupons", methods=["GET"])
def get_coupons():
  return jsonify(coupons)

coupons = [
  {"_id": "1", "code": "GOGO10", "discount": 10},
  {"_id": "2", "code": "SPECIAL25", "discount": 25},
  {"_id": "3", "code": "FAVORITE50", "discount": 50}
]

@app.route("/api/coupons/count", methods=["GET"])
def count_coupons():
  count_coupons = len(coupons)
  return jsonify(count_coupons)

@app.route("/api/coupons/<string:coupon_id>", methods=["GET"])
def coupon_info(coupon_id):
  print(f"coupon id = {coupon_id}")
  for coupon in coupons:
    print(coupon)
    if str(coupon.get("_id")) == coupon_id:
      return jsonify({
        "success": True,
        "message": "coupon retrieved",
        "data": coupon
      }), 200

  return jsonify({
    "success": False,
    "message": "coupon not found"
  }), 404

@app.route("/api/coupons", methods=["POST"])
def create_coupon():
  new_coupon = request.get_json()
  new_coupon["_id"] = str(uuid.uuid4())
  coupons.append(new_coupon)
  print(new_coupon)

  return jsonify({
    "success": True,
    "message": "Coupon created successfully",
    "data": new_coupon
  }), 201









@app.route ("/user", methods=["GET"])
def user_info():
  user_info = {
    "name": "Cole",
    "role": "Student Developer",
    "is_active": True,
    "favorite_technologies": ["React","Python","Javascript"]
  }
  return jsonify(user_info)

#http://127.0.0.1:5000/greet/cole
@app.route("/greet/<string:name>", methods=["GET"])
def say_hello(name):
  return jsonify({"message": f"Hello {name}"})

products = [
  {
    "id": "1",
    "title": "Switch 2 console",
    "price": 499.99,
    "category": "Electronics",
    "image": "https://picsum.photos/300/200?random=1",
  },
  {
    "id": "2",
    "title": "Smart Refrigerator",
    "price": 999.99,
    "category": "Kitchen",
    "image": "https://picsum.photos/300/200?random=1",
  },
  {
    "id": "3",
    "title": "Bluetooth Speaker",
    "price": 79.99,
    "category": "Electronics",
    "image": "https://picsum.photos/300/200?random=1",
  }
]

@app.route("/api/products", methods=["GET"])
def get_products():
  return jsonify(products)

@app.route("/api/products/<string:product_id>", methods=["GET"])
def product_info(product_id):
  print(f"product id = {product_id}")
  for product in products:
    print(product)
    if product["id"] == product_id:
      return jsonify({
        "success": True,
        "message": "Product retrieved",
        "data": product
      }), 200

  return jsonify({
    "success": False,
    "message": "product not found"
  }), 404

@app.route("/api/products", methods=["POST"])
def create_product():
  new_product = request.get_json()
  new_product["id"] = str(uuid.uuid4())
  products.append(new_product)
  print(new_product)


  return jsonify({
    "success": True,
    "message": "Product created successfully"
  }), 201
  


app.run(debug=True)