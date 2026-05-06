from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np
import os
from PIL import Image
import io
import base64
from model_train import train

app = FastAPI(title="MNIST Digit Classifier API")

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variable for the model
model = None

def load_model():
    global model
    if not os.path.exists('model.pkl'):
        print("model.pkl not found. Training model...")
        train()
    
    print("Loading model.pkl...")
    model = joblib.load('model.pkl')

@app.on_event("startup")
async def startup_event():
    load_model()

class PredictionRequest(BaseModel):
    image: str  # Base64 encoded image

@app.get("/")
def read_root():
    return {"message": "MNIST Digit Classifier API is running"}

@app.post("/predict")
async def predict(request: PredictionRequest):
    global model
    if model is None:
        load_model()
    
    try:
        # Decode base64 image
        header, encoded = request.image.split(",", 1) if "," in request.image else ("", request.image)
        image_data = base64.b64decode(encoded)
        image = Image.open(io.BytesIO(image_data)).convert('L') # Convert to grayscale
        
        # Resize to 28x28 (MNIST standard)
        image = image.resize((28, 28))
        
        # Convert to numpy array and flatten
        pixel_data = np.array(image).reshape(1, -1) / 255.0
        
        # Predict
        prediction = model.predict(pixel_data)[0]
        
        # Get confidence (if model supports predict_proba)
        probabilities = model.predict_proba(pixel_data)
        confidence = float(np.max(probabilities))
        
        return {
            "prediction": str(prediction),
            "confidence": confidence
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 3000))
    uvicorn.run(app, host="0.0.0.0", port=port)
