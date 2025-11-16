from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel
import os
from bson import ObjectId
from dotenv import load_dotenv

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

client = AsyncIOMotorClient(MONGO_URI)
db = client["euron"]
euron_data = db["euron_col"]
app = FastAPI()

class EuronData(BaseModel):
    name: str
    phone: int
    city: str
    course: str

@app.post("/euron/insert")
async def euron_data_insert_helper(data: EuronData):
    result= await euron_data.insert_one(data.dict())
    return str(result.inserted_id)    

# @app.get("/euron/get")  
# async def get_euron_data():
#     items = []
#     coll = await euron_data.find()
#     for item in coll:
#          items.append(item)
#     return items


def euron_helper(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc


@app.get("/euron/getdata")
async def get_euron_data():
    iterms = []
    cursor = euron_data.find({})
    async for document in cursor:
        iterms.append(euron_helper(document))
    return iterms
