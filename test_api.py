import requests
import cv2
import numpy as np
import os

# Create a dummy video file for testing
def create_dummy_video(filename="test_video.mp4", duration=2):
    height, width = 480, 640
    fps = 30
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    video = cv2.VideoWriter(filename, fourcc, fps, (width, height))
    
    for _ in range(fps * duration):
        frame = np.random.randint(0, 255, (height, width, 3), dtype=np.uint8)
        video.write(frame)
    
    video.release()
    print(f"Created dummy video: {filename}")

def test_api():
    url = "http://127.0.0.1:8000/generate-config"
    video_file = "test_video.mp4"
    
    if not os.path.exists(video_file):
        create_dummy_video(video_file)
        
    print(f"Uploading {video_file} to {url}...")
    try:
        with open(video_file, "rb") as f:
            files = {"file": f}
            response = requests.post(url, files=files)
            
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Response JSON:")
            print(response.json())
        else:
            print("Error Response:")
            print(response.text)
    except Exception as e:
        print(f"Test failed: {e}")
    finally:
        if os.path.exists(video_file):
            os.remove(video_file)

if __name__ == "__main__":
    test_api()
