from pydantic import BaseModel
from typing import Optional

class Observation(BaseModel):
    subject: str
    body: str
    sender: str
    step: int
    total_steps: int

class Action(BaseModel):
    category: str  # one of: urgent, normal, spam, support, billing, feedback

class Reward(BaseModel):
    value: float
    reason: str
    correct_label: Optional[str] = None
    predicted_label: Optional[str] = None