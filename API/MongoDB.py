

# MONGO_URI = 'mongodb+srv://22cs10an58_db_user:OLfXBLIfwdOXE4Gr@cluster0.9wxunod.mongodb.net/'
# DB_NAME = "test.db"

# client = AsyncIOMotorClient(MONGO_URI)
# db = client[DB_NAME]

# from fastapi import FastAPI
# app = FastAPI()

# @app.get("/")
# async def root():
#     return{"message": "Server running"}

# @app.post("/add_user")
# async def add_user(user: dict):
#     result = await db.users.insert_one(user)
#     return {"inserted_id": str(result.inserted_id)}

# @app.get ("/users")
# async def get_users():
#     users = await db.users.find().to_list(100)
#     # Convert ObjectId
#     for u in users:
#         u["_id"] = str(u["_id"])
#     return users
