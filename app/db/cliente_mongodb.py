from pymongo import MongoClient
from app.core.config import settings


cliente_db = MongoClient(settings.MONGODB_URI)
database = cliente_db[settings.MONGODB_DB_NAME]
