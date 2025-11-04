"""
Pydantic models and schemas for DataShield LLM
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class LLMProvider(str, Enum):
    """Supported LLM providers"""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"


class EntityType(str, Enum):
    """Types of sensitive entities"""
    PERSON = "PERSON"
    EMAIL = "EMAIL_ADDRESS"
    PHONE = "PHONE_NUMBER"
    CREDIT_CARD = "CREDIT_CARD"
    SSN = "SSN"
    IP_ADDRESS = "IP_ADDRESS"
    LOCATION = "LOCATION"
    ORGANIZATION = "ORGANIZATION"
    FINANCIAL_DATA = "FINANCIAL_DATA"
    API_KEY = "API_KEY"
    MEDICAL_LICENSE = "MEDICAL_LICENSE"


class DetectedEntity(BaseModel):
    """Detected sensitive entity"""
    entity_type: str
    text: str
    start: int
    end: int
    score: float
    masked_value: str


class ProtectedLLMRequest(BaseModel):
    """Request model for protected LLM processing"""
    prompt: str = Field(..., description="User input prompt")
    user_id: str = Field(..., description="User identifier")
    llm_provider: LLMProvider = Field(default=LLMProvider.OPENAI, description="LLM provider to use")
    model: Optional[str] = Field(None, description="Specific model to use")
    context: Optional[Dict[str, Any]] = Field(default=None, description="Additional context for detection")
    embeddings: Optional[List[float]] = Field(default=None, description="Vector embeddings to sanitize")
    max_tokens: Optional[int] = Field(default=4096, description="Maximum tokens for LLM response")
    temperature: Optional[float] = Field(default=0.7, description="LLM temperature setting")


class ProtectedLLMResponse(BaseModel):
    """Response model for protected LLM processing"""
    response: str = Field(..., description="LLM response with privacy protection")
    entities_masked: List[DetectedEntity] = Field(..., description="List of masked entities")
    risk_score: float = Field(..., description="Privacy risk score (0-1)")
    audit_id: str = Field(..., description="Audit log identifier")
    metadata: Dict[str, Any] = Field(..., description="Additional metadata")


class AuditLog(BaseModel):
    """Audit log entry"""
    id: str
    timestamp: datetime
    user_id: str
    action: str
    data_classification: str
    risk_score: float
    entities_masked: int
    request_hash: str
    metadata: Dict[str, Any]


class AnalysisResult(BaseModel):
    """Text analysis result"""
    entities_found: List[DetectedEntity]
    masked_text: str
    risk_level: str
    confidence_scores: Dict[str, float]
