
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from ai_matching import match_opportunities

app = FastAPI(title="SkillHub API")

# Allow the HTML frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Receive student information
class StudentProfile(BaseModel):
    skills: list[str] = Field(default_factory=list)
    text: str = ""
    year: int = 1
    branch: str = "CSE"


# Test whether backend is running
@app.get("/")
def home():
    return {
        "message": "SkillHub backend is running!"
    }


# Main matching API
@app.post("/match")
def match(profile: StudentProfile):

    if not profile.skills and not profile.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Please provide skills or resume text."
        )

    try:
        student_data = profile.model_dump()

        results = match_opportunities(student_data)

        return results

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
