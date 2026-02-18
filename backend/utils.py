import cv2
import base64
import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_frames(video_path, seconds_per_frame=2):
    """
    Extracts frames from a video file at a specified interval.
    Args:
        video_path (str): Path to the video file.
        seconds_per_frame (int): Interval in seconds to extract a frame.
    Returns:
        list: List of base64 encoded strings of the frames.
    """
    video = cv2.VideoCapture(video_path)
    base64_frames = []
    
    if not video.isOpened():
        print(f"Error: Could not open video file {video_path}")
        return []

    fps = video.get(cv2.CAP_PROP_FPS)
    frames_to_skip = int(fps * seconds_per_frame)
    
    count = 0
    while video.isOpened():
        ret, frame = video.read()
        if not ret:
            break
            
        if count % frames_to_skip == 0:
            # Resize constraints: OpenAI recommends resizing to 512px on shortest side to save tokens if detail allows,
            # or keeping original if fine detail needed. For MVP, we'll keep original or maybe scale down if massive.
            # Let's resize large images to max 768px height to be safe on tokens/time for now.
            height, width = frame.shape[:2]
            if height > 768:
                scale_factor = 768 / height
                new_width = int(width * scale_factor)
                frame = cv2.resize(frame, (new_width, 768))

            _, buffer = cv2.imencode(".jpg", frame)
            base64_frames.append(base64.b64encode(buffer).decode("utf-8"))
            
        count += 1

    video.release()
    print(f"Extracted {len(base64_frames)} frames from video.")
    return base64_frames


def analyze_video(frames, system_prompt_context=""):
    """
    Sends frames to OpenAI GPT-4o to extract steps.
    """
    if not frames:
        return {"error": "No frames extracted"}

    # Construct the user message with frames
    content = [
        {"type": "text", "text": "Analyze this video of a vocational task. Break it down into structured steps as per the JSON schema requested. providing a title, description, tools used, safety warnings, and a list of steps with success criteria."}
    ]
    
    # Add frames to content (subsampling if too many to avoid token limits)
    # GPT-4o has a large context, but let's be reasonable. 50-100 frames is usually fine.
    # If we have hundreds, take every nth frame.
    step = max(1, len(frames) // 50) 
    for frame in frames[::step]:
        content.append({
            "type": "image_url",
            "image_url": {
                "url": f"data:image/jpeg;base64,{frame}",
                "detail": "low" # Use low detail for speed/cost in MVP, switch to high if needed
            }
        })

    # Expected JSON schema structure guidance in system prompt
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": """You are an expert technical writer for vocational training. 
                Output purely strictly valid JSON. No markdown backticks.
                
                The JSON structure must be:
                {
                  "title": "String",
                  "system_prompt": "String (A generic prompt for an AI agent acting as the instructor for this specific lesson)",
                  "description": "String",
                  "required_tools": [{"name": "String", "usage": "String", "type": "String", "spec": "String"}],
                  "steps": [
                    {
                      "title": "String",
                      "description": "String",
                      "tools_needed": ["String"],
                      "success_criteria": "String",
                      "safety_critical": "Boolean"
                    }
                  ]
                }
                
                """ + system_prompt_context
            },
            {
                "role": "user",
                "content": content
            }
        ],
        temperature=0.2,
        max_tokens=4000,
        response_format={"type": "json_object"}
    )
    
    try:
        return json.loads(response.choices[0].message.content)
    except json.JSONDecodeError:
        return {"error": "Failed to parse OpenAI response", "raw_content": response.choices[0].message.content}
