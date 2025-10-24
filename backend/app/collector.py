# collector.py
import csv
import asyncio
import os
from datetime import datetime
from db import posts_col, iocs_col
from nlp_processor import extract_iocs

BASE = os.path.dirname(__file__)
SAMPLE_FILE = os.path.join(BASE, "sample_data", "sample_posts.csv")

async def ingest_sample():
    """Read sample CSV and insert posts + extracted IOCs into MongoDB."""
    if not os.path.exists(SAMPLE_FILE):
        print("Sample file not found:", SAMPLE_FILE)
        return

    count = 0
    with open(SAMPLE_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for r in reader:
            doc = {
                "source": r.get("source", "sample"),
                "content": r.get("content", ""),
                "url": r.get("url"),
                "collected_at": datetime.utcnow()
            }
            await posts_col.insert_one(doc)
            # extract iocs
            iocs = extract_iocs(r.get("content",""), source=doc["source"])
            for i in iocs:
                await iocs_col.update_one(
                    {"type": i["type"], "value": i["value"]},
                    {"$setOnInsert": {**i, "detected_at": datetime.utcnow()}},
                    upsert=True
                )
            count += 1
    print(f"Ingested {count} sample posts")

if __name__ == "__main__":
    asyncio.run(ingest_sample())
