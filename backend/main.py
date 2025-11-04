"""
DataShield LLM - Main Application Entry Point
Privacy Protection for AI Models
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import uvicorn
from dotenv import load_dotenv
import os

from services.data_detection import DataDetectionService
from services.embedding_sanitization import EmbeddingSanitizationService
from services.output_filtering import OutputFilteringService
from services.audit_logging import AuditLoggingService
from services.llm_integration import LLMIntegrationService
from models.schemas import ProtectedLLMRequest, ProtectedLLMResponse

# Load environment variables
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    print("🚀 DataShield LLM is starting up...")
    print("✅ Privacy protection services initialized")
    yield
    # Shutdown
    print("🔒 DataShield LLM is shutting down...")


# Initialize FastAPI app
app = FastAPI(
    title="DataShield LLM",
    description="Privacy Protection for AI Models",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
data_detection_service = DataDetectionService()
embedding_sanitization_service = EmbeddingSanitizationService()
output_filtering_service = OutputFilteringService()
audit_logging_service = AuditLoggingService()
llm_integration_service = LLMIntegrationService()


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "DataShield LLM - Privacy Protection for AI Models",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "services": {
            "data_detection": "operational",
            "embedding_sanitization": "operational",
            "output_filtering": "operational",
            "audit_logging": "operational",
            "llm_integration": "operational"
        }
    }


@app.post("/api/v1/process", response_model=ProtectedLLMResponse)
async def process_with_protection(request: ProtectedLLMRequest):
    """
    Main endpoint: Process user input through DataShield LLM pipeline
    
    Workflow:
    1. Context-aware scan & mask sensitive data
    2. Sanitize embeddings (if applicable)
    3. Process through LLM
    4. Filter output for privacy risks
    5. Log securely with audit trail
    """
    try:
        # Step 1: Detect and mask sensitive data
        detection_result = await data_detection_service.detect_and_mask(
            text=request.prompt,
            context=request.context
        )
        
        # Step 2: Sanitize embeddings (if embeddings are provided)
        if request.embeddings:
            sanitized_embeddings = await embedding_sanitization_service.sanitize(
                embeddings=request.embeddings
            )
        else:
            sanitized_embeddings = None
        
        # Step 3: Process through LLM with masked input
        llm_response = await llm_integration_service.process(
            masked_prompt=detection_result["masked_text"],
            provider=request.llm_provider,
            model=request.model,
            sanitized_embeddings=sanitized_embeddings
        )
        
        # Step 4: Filter output for privacy risks
        filtered_output = await output_filtering_service.filter_output(
            output=llm_response["response"],
            original_entities=detection_result["entities"]
        )
        
        # Step 5: Create audit log
        await audit_logging_service.log_request(
            user_id=request.user_id,
            request_data=request.dict(),
            detection_result=detection_result,
            risk_score=filtered_output["risk_score"],
            entities_masked=len(detection_result["entities"])
        )
        
        # Return protected response
        return ProtectedLLMResponse(
            response=filtered_output["filtered_text"],
            entities_masked=detection_result["entities"],
            risk_score=filtered_output["risk_score"],
            audit_id=audit_logging_service.last_audit_id,
            metadata={
                "original_prompt_length": len(request.prompt),
                "masked_prompt_length": len(detection_result["masked_text"]),
                "entities_detected": len(detection_result["entities"]),
                "output_filtered": filtered_output["was_filtered"]
            }
        )
        
    except Exception as e:
        # Log error securely
        await audit_logging_service.log_error(
            error=str(e),
            user_id=request.user_id,
            request_data=request.dict()
        )
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")


@app.post("/api/v1/analyze")
async def analyze_text(text: str):
    """Analyze text for sensitive data without processing through LLM"""
    try:
        detection_result = await data_detection_service.detect_and_mask(text=text)
        return {
            "entities_found": detection_result["entities"],
            "masked_text": detection_result["masked_text"],
            "risk_level": "high" if len(detection_result["entities"]) > 5 else "medium" if len(detection_result["entities"]) > 0 else "low"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    
    print(f"🛡️  DataShield LLM Starting on {host}:{port}")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
