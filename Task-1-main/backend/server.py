from fastapi import FastAPI, APIRouter
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models for Intern Portal
class InternProfile(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    referral_code: str
    total_donations: float = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)

class InternProfileCreate(BaseModel):
    name: str
    email: str

class LoginRequest(BaseModel):
    email: str
    password: str

class SignupRequest(BaseModel):
    name: str
    email: str
    password: str

class DonationRecord(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    intern_id: str
    amount: float
    donor_name: str
    message: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Reward(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    threshold: float
    icon: str


# Routes for Intern Portal
@api_router.get("/")
async def root():
    return {"message": "Intern Portal API"}

# Get intern profile
@api_router.get("/intern/profile/{intern_id}")
async def get_intern_profile(intern_id: str):
    intern = await db.interns.find_one({"id": intern_id})
    if not intern:
        return {"error": "Intern not found"}
    return InternProfile(**intern)

# Get the demo intern (Aman Kumar Yadav)
@api_router.get("/intern/demo")
async def get_demo_intern():
    # Check if demo intern exists, if not create it
    demo_intern = await db.interns.find_one({"email": "yadavamanmau@gmail.com"})
    
    if not demo_intern:
        # Create demo intern
        demo_data = {
            "id": str(uuid.uuid4()),
            "name": "Aman Kumar Yadav",
            "email": "yadavamanmau@gmail.com",
            "referral_code": "AMN2024REF",
            "total_donations": 15750.0,
            "created_at": datetime.utcnow()
        }
        await db.interns.insert_one(demo_data)
        demo_intern = demo_data
    
    return InternProfile(**demo_intern)

# Dummy login
@api_router.post("/auth/login")
async def login(request: LoginRequest):
    # This is a dummy login - always returns success for demo purposes
    return {
        "success": True,
        "message": "Login successful",
        "intern_id": "demo_intern_id",
        "name": "Aman Kumar Yadav"
    }

# Dummy signup
@api_router.post("/auth/signup")
async def signup(request: SignupRequest):
    # This is a dummy signup - always returns success for demo purposes
    return {
        "success": True,
        "message": "Signup successful",
        "intern_id": str(uuid.uuid4()),
        "name": request.name
    }

# Get rewards/unlockables
@api_router.get("/rewards")
async def get_rewards():
    rewards = [
        {
            "id": "1",
            "name": "Bronze Badge",
            "description": "Raised $1,000+",
            "threshold": 1000.0,
            "icon": "🥉",
            "unlocked": True
        },
        {
            "id": "2", 
            "name": "Silver Badge",
            "description": "Raised $5,000+",
            "threshold": 5000.0,
            "icon": "🥈",
            "unlocked": True
        },
        {
            "id": "3",
            "name": "Gold Badge", 
            "description": "Raised $10,000+",
            "threshold": 10000.0,
            "icon": "🥇",
            "unlocked": True
        },
        {
            "id": "4",
            "name": "Diamond Badge",
            "description": "Raised $20,000+", 
            "threshold": 20000.0,
            "icon": "💎",
            "unlocked": False
        },
        {
            "id": "5",
            "name": "Gift Card",
            "description": "Amazon $50 Gift Card",
            "threshold": 15000.0,
            "icon": "🎁",
            "unlocked": True
        }
    ]
    return rewards

# Get recent donations for demo
@api_router.get("/donations/recent/{intern_id}")
async def get_recent_donations(intern_id: str):
    # Return dummy recent donations
    donations = [
        {
            "id": "1",
            "intern_id": intern_id,
            "amount": 500.0,
            "donor_name": "John Smith",
            "message": "Great work on the project!",
            "created_at": datetime.utcnow().isoformat()
        },
        {
            "id": "2", 
            "intern_id": intern_id,
            "amount": 250.0,
            "donor_name": "Sarah Johnson",
            "message": "Keep up the good work!",
            "created_at": datetime.utcnow().isoformat()
        },
        {
            "id": "3",
            "intern_id": intern_id,
            "amount": 750.0,
            "donor_name": "Mike Wilson",
            "message": "Impressed by your dedication.",
            "created_at": datetime.utcnow().isoformat()
        }
    ]
    return donations

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()