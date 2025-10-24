# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
#from db import posts_col, iocs_col, alerts_col
from models import Alert
import uvicorn
from mongodb_connect import client

app = FastAPI(title="DarkWeb CTI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only! restrict in production
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def roothandler():
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
        db=client.get_database("posts")
        collection=db.get_collection("posts")
        print(collection)
    except Exception as e:
        print(e)



@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/posts")
async def list_posts(limit: int = 50, skip: int = 0):
    db=client.get_database("posts")
    posts_col=db.get_collection("posts")
    cursor = posts_col.find().sort("collected_at", -1).skip(skip).limit(limit)
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        items.append(doc)
    return items

@app.get("/iocs")
async def list_iocs(limit: int = 200, skip: int = 0):
    db=client.get_database("posts")
    iocs_col=db.get_collection("iocs")
    cursor = iocs_col.find().sort("detected_at", -1).skip(skip).limit(limit)
    items = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        items.append(doc)
    return items


@app.get("/alerts")
async def get_alerts():
    db=client.get_database("posts")
    alerts_col=db.get_collection("alerts")
    cursor = alerts_col.find().sort("created_at", -1)
    out = []
    print(cursor)
    async for d in cursor:
        # d["_id"] = str(d["_id"])
        # out.append(d)
        # print(d)
        pass


@app.get("/ingest/sample")
async def ingest_sample_endpoint():
    import collector
    await collector.ingest_sample()
    return {"status": "ingestion_completed"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=3001, reload=True)
