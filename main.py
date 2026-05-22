# main.py
from fastapi import FastAPI
from schemas import AnalysisRequest
from text_processing import clean_raw_text

app = FastAPI()

@app.post("/analyze")
async def analyze_misinformation(payload: AnalysisRequest):
    # 1. Intercept and clean the incoming text
    cleaned_data = clean_raw_text(payload.text)
    
    # 2. TODO (Phase 3): Pass cleaned_data to the senior's ML model here
    # fake_prediction = ml_model.predict(cleaned_data)
    
    # 3. Return the response (currently acting as an echo server for frontend testing)
    return {
        "status": "success",
        "original_received": payload.text,
        "cleaned_output": cleaned_data,
        "mock_result": "False Info" # Placeholder until the model is integrated
    }