from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from collections import defaultdict

app = FastAPI()

EMAIL = "23f2000576@ds.study.iitm.ac.in"
API_KEY = "ak_t385i24aq9ilh4s3cjtmbe64"

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- Models ----------------
class Event(BaseModel):
    user: str
    amount: float
    ts: int

class AnalyticsRequest(BaseModel):
    events: List[Event]

# ---------------- Root ----------------
@app.get("/")
def root():
    return {"message": "Analytics API Running"}

# ---------------- Analytics ----------------
@app.post("/analytics")
def analytics(
    data: AnalyticsRequest,
    x_api_key: str = Header(None, alias="X-API-Key"),
):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    total_events = len(data.events)
    unique_users = len(set(e.user for e in data.events))

    revenue = 0.0
    user_totals = defaultdict(float)

    for e in data.events:
        if e.amount > 0:
            revenue += e.amount
            user_totals[e.user] += e.amount

    top_user = max(user_totals, key=user_totals.get) if user_totals else ""

    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user,
    }