"""
Utility functions for DataShield LLM
"""

import hashlib
import json
from typing import Any, Dict


def hash_data(data: str) -> str:
    """
    Create SHA-256 hash of data
    
    Args:
        data: Data to hash
        
    Returns:
        Hex digest of hash
    """
    return hashlib.sha256(data.encode()).hexdigest()


def sanitize_dict(data: Dict[str, Any], keys_to_remove: list) -> Dict[str, Any]:
    """
    Remove sensitive keys from dictionary
    
    Args:
        data: Dictionary to sanitize
        keys_to_remove: List of keys to remove
        
    Returns:
        Sanitized dictionary
    """
    sanitized = data.copy()
    for key in keys_to_remove:
        sanitized.pop(key, None)
    return sanitized


def validate_api_key(api_key: str) -> bool:
    """
    Validate API key format
    
    Args:
        api_key: API key to validate
        
    Returns:
        True if valid format, False otherwise
    """
    if not api_key:
        return False
    
    # Check for common API key patterns
    if api_key.startswith("sk-") and len(api_key) > 20:
        return True
    if api_key.startswith("sk-ant-") and len(api_key) > 20:
        return True
    
    return False


def format_entities_for_display(entities: list) -> str:
    """
    Format detected entities for human-readable display
    
    Args:
        entities: List of detected entities
        
    Returns:
        Formatted string
    """
    if not entities:
        return "No sensitive entities detected"
    
    entity_summary = {}
    for entity in entities:
        entity_type = entity.get("entity_type", "UNKNOWN")
        entity_summary[entity_type] = entity_summary.get(entity_type, 0) + 1
    
    parts = [f"{count} {entity_type}" for entity_type, count in entity_summary.items()]
    return ", ".join(parts)
