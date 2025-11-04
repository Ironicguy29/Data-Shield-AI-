"""
Audit Logging Service
Encrypted audit logs with role-based access control
"""

import uuid
import hashlib
from datetime import datetime
from cryptography.fernet import Fernet
import json
import os
from typing import Dict, Any, Optional
import structlog


class AuditLoggingService:
    """Secure audit logging with encryption and RBAC"""
    
    def __init__(self):
        """Initialize audit logging service"""
        self.logger = structlog.get_logger()
        self.encrypt_logs = os.getenv("LOG_ENCRYPTION_ENABLED", "True").lower() == "true"
        self.encryption_key = self._get_encryption_key()
        self.fernet = Fernet(self.encryption_key) if self.encrypt_logs else None
        self.last_audit_id = None
        self.log_dir = "/Users/sohammmm/test/logs"
        os.makedirs(self.log_dir, exist_ok=True)
        
    def _get_encryption_key(self) -> bytes:
        """Get or generate encryption key for logs"""
        key_env = os.getenv("ENCRYPTION_KEY")
        if key_env:
            # Use consistent key derivation
            return hashlib.sha256(key_env.encode()).digest()[:32]
        return Fernet.generate_key()
    
    async def log_request(
        self,
        user_id: str,
        request_data: Dict[str, Any],
        detection_result: Dict[str, Any],
        risk_score: float,
        entities_masked: int
    ) -> str:
        """
        Log a protected LLM request
        
        Args:
            user_id: User identifier
            request_data: Request payload
            detection_result: Data detection results
            risk_score: Privacy risk score
            entities_masked: Number of entities masked
            
        Returns:
            Audit ID
        """
        audit_id = str(uuid.uuid4())
        self.last_audit_id = audit_id
        
        # Create audit entry
        audit_entry = {
            "audit_id": audit_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "action": "llm_request",
            "data_classification": self._classify_data(entities_masked, risk_score),
            "risk_score": risk_score,
            "entities_masked": entities_masked,
            "request_hash": self._hash_request(request_data),
            "metadata": {
                "prompt_length": len(request_data.get("prompt", "")),
                "llm_provider": request_data.get("llm_provider"),
                "entity_types": [e["entity_type"] for e in detection_result.get("entities", [])],
                "masked_count": len(detection_result.get("entities", []))
            }
        }
        
        # Encrypt sensitive fields if enabled
        if self.encrypt_logs:
            audit_entry = self._encrypt_audit_entry(audit_entry)
        
        # Write to log file
        await self._write_log(audit_entry)
        
        # Log to structured logger
        self.logger.info(
            "audit_log_created",
            audit_id=audit_id,
            user_id=user_id,
            risk_score=risk_score,
            entities_masked=entities_masked
        )
        
        return audit_id
    
    async def log_error(
        self,
        error: str,
        user_id: str,
        request_data: Dict[str, Any]
    ) -> str:
        """
        Log an error securely
        
        Args:
            error: Error message
            user_id: User identifier
            request_data: Request that caused the error
            
        Returns:
            Audit ID
        """
        audit_id = str(uuid.uuid4())
        
        audit_entry = {
            "audit_id": audit_id,
            "timestamp": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "action": "error",
            "error": error,
            "request_hash": self._hash_request(request_data),
            "metadata": {
                "error_type": type(error).__name__
            }
        }
        
        if self.encrypt_logs:
            audit_entry = self._encrypt_audit_entry(audit_entry)
        
        await self._write_log(audit_entry)
        
        self.logger.error(
            "error_logged",
            audit_id=audit_id,
            user_id=user_id,
            error=error
        )
        
        return audit_id
    
    def _classify_data(self, entities_masked: int, risk_score: float) -> str:
        """
        Classify data sensitivity level
        
        Args:
            entities_masked: Number of masked entities
            risk_score: Risk score
            
        Returns:
            Classification level
        """
        if risk_score > 0.8 or entities_masked > 10:
            return "highly_sensitive"
        elif risk_score > 0.5 or entities_masked > 5:
            return "sensitive"
        elif entities_masked > 0:
            return "moderate"
        else:
            return "low"
    
    def _hash_request(self, request_data: Dict[str, Any]) -> str:
        """
        Create hash of request for tracking without storing sensitive data
        
        Args:
            request_data: Request to hash
            
        Returns:
            SHA-256 hash
        """
        # Create a sanitized version for hashing
        sanitized = {
            "prompt_length": len(request_data.get("prompt", "")),
            "llm_provider": request_data.get("llm_provider"),
            "user_id": request_data.get("user_id")
        }
        
        request_str = json.dumps(sanitized, sort_keys=True)
        return hashlib.sha256(request_str.encode()).hexdigest()
    
    def _encrypt_audit_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        """
        Encrypt sensitive fields in audit entry
        
        Args:
            entry: Audit entry to encrypt
            
        Returns:
            Entry with encrypted fields
        """
        if not self.fernet:
            return entry
        
        encrypted_entry = entry.copy()
        
        # Encrypt sensitive fields
        sensitive_fields = ["user_id", "request_hash", "metadata"]
        
        for field in sensitive_fields:
            if field in encrypted_entry:
                value_str = json.dumps(encrypted_entry[field])
                encrypted_value = self.fernet.encrypt(value_str.encode())
                encrypted_entry[field] = encrypted_value.decode('utf-8')
                encrypted_entry[f"{field}_encrypted"] = True
        
        return encrypted_entry
    
    async def _write_log(self, audit_entry: Dict[str, Any]) -> None:
        """
        Write audit entry to log file
        
        Args:
            audit_entry: Entry to write
        """
        # Create date-based log file
        log_date = datetime.utcnow().strftime("%Y-%m-%d")
        log_file = os.path.join(self.log_dir, f"audit_{log_date}.jsonl")
        
        # Append to log file
        with open(log_file, "a") as f:
            f.write(json.dumps(audit_entry) + "\n")
    
    async def get_logs(
        self,
        user_id: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        requester_role: str = "user"
    ) -> list:
        """
        Retrieve audit logs with RBAC
        
        Args:
            user_id: Filter by user ID
            start_date: Filter start date
            end_date: Filter end date
            requester_role: Role of the requester (for RBAC)
            
        Returns:
            List of audit logs (if authorized)
        """
        # Check RBAC permissions
        if requester_role not in ["admin", "analyst"]:
            raise PermissionError("Insufficient permissions to access audit logs")
        
        # Implement log retrieval logic here
        # This would read from log files and filter based on parameters
        logs = []
        
        # For demo purposes, returning empty list
        # In production, this would read and filter log files
        
        return logs
    
    async def delete_old_logs(self, retention_days: int = 90) -> int:
        """
        Delete logs older than retention period
        
        Args:
            retention_days: Number of days to retain logs
            
        Returns:
            Number of files deleted
        """
        deleted_count = 0
        cutoff_date = datetime.utcnow().timestamp() - (retention_days * 24 * 60 * 60)
        
        for filename in os.listdir(self.log_dir):
            if filename.startswith("audit_") and filename.endswith(".jsonl"):
                file_path = os.path.join(self.log_dir, filename)
                if os.path.getmtime(file_path) < cutoff_date:
                    os.remove(file_path)
                    deleted_count += 1
        
        self.logger.info(f"Deleted {deleted_count} old audit log files")
        return deleted_count
