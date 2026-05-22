# schemas.py
from pydantic import BaseModel

class AnalysisRequest(BaseModel):
    # Expecting a JSON object like: {"text": "OMG! Check this out https://fake.url.com !!!"}
    text: str
    