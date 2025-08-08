import httpx, os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
BASE_URL = "https://maps.googleapis.com/maps/api/place/textsearch/json"

async def search_places(query: str):
    params = {
        "query": query,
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
