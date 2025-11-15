from pymongo import MongoClient
import json

client = MongoClient("mongodb+srv://11Imanarisman:11Imanarisman@cluster0.djgfsd5.mongodb.net/?appName=Cluster0")

# ✅ Gunakan 'common' sebagai nama database
db = client["common"]

# ✅ Gunakan 'smartshopper.common_info' sebagai nama collection
collection = db["smartshopper.common_info"]

# Load data dari file JSON
with open("common_info.json", "r") as file:
    data = json.load(file)

# Upload data ke MongoDB
collection.insert_many(data)
print("✅ Data berhasil diupload ke MongoDB!")
