from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import httpx, os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

app = FastAPI()

# Aktifkan CORS agar bisa diakses dari WebUI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Google Maps LLM API is running!"}

BASE_URL = "https://maps.googleapis.com/maps/api/place/textsearch/json"

@app.get("/search")
async def search_location(q: str = Query(..., description="Query like 'cafe di bandung'")):
    params = {
        "query": q,
        "key": API_KEY
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params)
        data = response.json()

        if data.get("status") != "OK":
            return {"error": data.get("error_message", "Unknown error")}

        results = []
        for place in data.get("results", [])[:5]:
            name = place.get("name")
            address = place.get("formatted_address")
            location = place["geometry"]["location"]
            lat, lng = location["lat"], location["lng"]
            gmaps_link = f"https://www.google.com/maps/search/?api=1&query={lat},{lng}"

            results.append({
                "name": name,
                "address": address,
                "link": gmaps_link
            })

        return {"places": results}
