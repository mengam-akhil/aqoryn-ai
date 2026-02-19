import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# ----------- REQUEST MODELS -----------

class ScriptRequest(BaseModel):
    topic: str
    language: str
    style: str

class ImageRequest(BaseModel):
    prompt: str

class VideoRequest(BaseModel):
    topic: str

# ----------- HOME -----------

@app.get("/")
def home():
    return {"message": "Aqoryn AI Creative Studio running"}

# ----------- SCRIPT GENERATOR -----------

@app.post("/generate-script")
def generate_script(req: ScriptRequest):

    intro = f"In a {req.style} tone, this story explores {req.topic}."

    body = f"""
    The world is evolving rapidly, and {req.topic} is at the center of this transformation.
    People are beginning to see new possibilities, new challenges, and new opportunities.

    As technology advances, society adapts, creating a future filled with innovation and creativity.
    """

    ending = "This is only the beginning of a much larger story that will shape the future."

    script = f"{intro}\n\n{body}\n\n{ending}"

    return {"script": script}


# ----------- IMAGE GENERATOR -----------

@app.post("/generate-image")
def generate_image(req: ImageRequest):
    prompt = req.prompt.replace(" ", "%20")
    image_url = f"https://image.pollinations.ai/prompt/{prompt}"
    return {"image_url": image_url}


# ----------- VIDEO GENERATOR -----------

@app.post("/generate-video")
def generate_video(req: VideoRequest):

    topic = req.topic

    scenes = [
        {
            "scene": 1,
            "description": f"Introduction to {topic}",
            "image_prompt": f"cinematic opening scene about {topic}",
            "narration": f"The story begins with an exploration of {topic} and its impact on the world."
        },
        {
            "scene": 2,
            "description": f"Challenges and developments in {topic}",
            "image_prompt": f"dramatic scene showing challenges of {topic}",
            "narration": f"As time progresses, new challenges and innovations emerge around {topic}."
        },
        {
            "scene": 3,
            "description": f"Future vision of {topic}",
            "image_prompt": f"futuristic vision of {topic}",
            "narration": f"The future holds exciting possibilities as {topic} continues to evolve."
        }
    ]

    return {
        "video_title": f"Story about {topic}",
        "total_scenes": len(scenes),
        "storyboard": scenes,
        "status": "Video storyboard generated successfully"
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
