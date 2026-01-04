import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGODB_URI)
db = client[DB_NAME]

def get_collection(name: str):
    return db[name]

def get_all_collections():
    return db.list_collection_names()

def get_all_collections_with_count():
    return {
        name: db[name].count_documents({})
        for name in db.list_collection_names()
    }
