from flask import Flask
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB (IMPORTANT LINE)
client = MongoClient("mongodb://db:27017/")
db = client["testdb"]
collection = db["messages"]

@app.route("/")
def home():
    collection.insert_one({"msg": "Hello from Docker"})
    return "Data inserted into MongoDB 🚀"

@app.route("/data")
def get_data():
    data = list(collection.find({}, {"_id": 0}))
    return str(data)

app.run(host="0.0.0.0", port=5000, debug=True)