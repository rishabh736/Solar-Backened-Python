from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import os

# 1. Initialize the App
app = FastAPI()

# 2. CORS Configuration (CRITICAL STEP)
# This tells the server: "It's okay to accept requests from these websites"
origins = [
    "http://localhost:5500",                # For local testing
    "http://127.0.0.1:5500",                # For local testing
    "https://astrocast-solar.vercel.app",   # REPLACE THIS with your actual Vercel URL
    "*"                                     # Allows ALL (Use this for Hackathon simplicity)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Define Data Models (What data do we expect?)
class ReportData(BaseModel):
    city: str
    efficiency: str
    savings: str
    # Optional fields
    temp: str = None
    date: str = datetime.now().isoformat()

# In-memory database (For demo purposes. Use MongoDB for real persistence)
fake_database = []

# 4. Routes / Endpoints

@app.get("/")
def home():
    """Health Check Route to keep Render awake"""
    return {"status": "active", "message": "AstroCast Python Backend is Running 🚀"}

@app.post("/api/save-report")
def save_report(data: ReportData):
    """Receives report data from Frontend and saves it"""
    try:
        # Here is where you would normally save to MongoDB
        # Example: collection.insert_one(data.dict())
        
        # For now, we save to our list
        record = data.dict()
        record['id'] = len(fake_database) + 1
        fake_database.append(record)
        
        print(f"✅ Received Data: {record}") # This shows in Render Logs
        
        return {
            "success": True,
            "message": f"Report for {data.city} saved successfully!",
            "total_reports": len(fake_database)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/get-reports")
def get_reports():
    """Fetch all saved reports (Optional)"""
    return {"reports": fake_database}

# 5. Run configuration (For Local Development)
if __name__ == "__main__":
    import uvicorn
    # This runs the server on port 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)