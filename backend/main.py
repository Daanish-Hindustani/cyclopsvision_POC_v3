from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import shutil
import os
import uuid
from .utils import extract_frames, analyze_video

app = FastAPI(title="Vocational AI Instructor Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Pydantic Models for Response Validation ---

class Tool(BaseModel):
    name: str
    usage: str
    type: Optional[str] = None
    spec: Optional[str] = None

class Step(BaseModel):
    id: Optional[str] = None
    order: Optional[int] = None
    title: str
    description: str
    tools_needed: List[str]
    success_criteria: str
    safety_critical: Optional[bool] = False
    visual_cue: Optional[str] = None
    voiceover_script: Optional[str] = None

class InstructorConfig(BaseModel):
    title: str
    system_prompt: str
    description: str
    difficulty: Optional[str] = "Intermediate"
    estimated_duration_minutes: Optional[int] = 30
    required_tools: List[Tool]
    steps: List[Step]
    safety_warnings: Optional[List[str]] = []

@app.get("/")
def read_root():
    return {"message": "Vocational AI Backend is running"}

@app.post("/generate-config", response_model=InstructorConfig)
async def generate_config(file: UploadFile = File(...)):
    # 1. Save uploaded video to temp file
    temp_filename = f"temp_{uuid.uuid4()}.mp4"
    temp_path = os.path.join("backend", temp_filename) # Save in current dir or specific temp dir
    
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # 2. Extract frames
        frames = extract_frames(temp_path, seconds_per_frame=2)
        
        if not frames:
            raise HTTPException(status_code=400, detail="Could not extract frames from video. Is it a valid video file?")

        # 3. Analyze with OpenAI
        # We can pass an optional context/system prompt modifier if we had one from the request body
        # For now, we use the default logic in utils.py
        result = analyze_video(frames)
        
        if "error" in result:
             raise HTTPException(status_code=500, detail=f"OpenAI Analysis failed: {result.get('error')}")

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
    finally:
        # 4. Cleanup
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
