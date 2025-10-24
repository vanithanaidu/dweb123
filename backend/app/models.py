# models.py
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class RawPost(BaseModel):
    source: str
    content: str
    url: Optional[str] = None
    collected_at: datetime = Field(default_factory=datetime.utcnow)

class IOC(BaseModel):
    type: str
    value: str
    confidence: float = 0.5
    extracted_from: str
    detected_at: datetime = Field(default_factory=datetime.utcnow)

class Alert(BaseModel):
    title: str
    description: str
    severity: str  # low/medium/high
    related_iocs: List[str] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    acknowledged: bool = False
