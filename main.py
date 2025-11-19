# main.py
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
from engine.agent_engine import AgentEngine

app = FastAPI()

# Add CORS middleware to allow React Native requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your app's domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = AgentEngine()

@app.get("/")
async def root():
    return {"status": "Server is running", "message": "Upload audio to /upload endpoint"}

@app.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    try:
        # Create temp directory if it doesn't exist
        os.makedirs("temp", exist_ok=True)
        
        # Save file with proper path
        path = f"temp/{file.filename}"
        
        with open(path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"File saved: {path}")
        print(f"File size: {os.path.getsize(path)} bytes")
        
        # Process the audio
        result = engine.process_audio(path)
        
        # Clean up
        os.remove(path)
        
        return {
            "success": True,
            "result": result,
            "filename": file.filename
        }
    
    except Exception as e:
        print(f"Error processing audio: {str(e)}")
        # Clean up on error
        if os.path.exists(path):
            os.remove(path)
        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    # Run on 0.0.0.0 to accept connections from any network interface
    uvicorn.run(app, host="0.0.0.0", port=8000)