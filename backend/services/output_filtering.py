"""
Output Filtering Service
Dynamic privacy risk assessment for LLM outputs
"""

import re
from typing import Dict, List, Any
import asyncio


class OutputFilteringService:
    """Filter LLM outputs for privacy risks"""
    
    def __init__(self):
        """Initialize output filtering service"""
        self.risk_threshold = 0.8
        self.sensitive_patterns = self._compile_patterns()
        
    def _compile_patterns(self) -> Dict[str, re.Pattern]:
        """Compile regex patterns for sensitive data detection"""
        return {
            "email": re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
            "phone": re.compile(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'),
            "ssn": re.compile(r'\b\d{3}-\d{2}-\d{4}\b'),
            "credit_card": re.compile(r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'),
            "ip_address": re.compile(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b'),
            "api_key": re.compile(r'\b[sS][kK]-[a-zA-Z0-9]{20,}\b'),
            "aws_key": re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
        }
    
    async def filter_output(
        self,
        output: str,
        original_entities: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Filter LLM output for privacy risks
        
        Args:
            output: LLM generated output
            original_entities: Entities detected in original input
            
        Returns:
            Filtered output with risk assessment
        """
        # Check for leaked sensitive data
        leaked_entities = await self._detect_leaked_data(output)
        
        # Calculate risk score
        risk_score = self._calculate_risk_score(leaked_entities, original_entities)
        
        # Filter output if risk is too high
        filtered_text = output
        was_filtered = False
        
        if risk_score > self.risk_threshold:
            filtered_text = await self._apply_filters(output, leaked_entities)
            was_filtered = True
        
        return {
            "filtered_text": filtered_text,
            "risk_score": risk_score,
            "was_filtered": was_filtered,
            "leaked_entities": leaked_entities,
            "warnings": self._generate_warnings(risk_score, leaked_entities)
        }
    
    async def _detect_leaked_data(self, text: str) -> List[Dict[str, Any]]:
        """
        Detect potentially leaked sensitive data in output
        
        Args:
            text: Output text to check
            
        Returns:
            List of detected leaks
        """
        leaks = []
        
        for pattern_name, pattern in self.sensitive_patterns.items():
            matches = pattern.finditer(text)
            for match in matches:
                leaks.append({
                    "type": pattern_name,
                    "value": match.group(),
                    "start": match.start(),
                    "end": match.end(),
                    "confidence": 0.9
                })
        
        # Check for confidential markers
        confidential_markers = [
            "confidential", "private", "secret", "internal only",
            "do not share", "proprietary", "classified"
        ]
        
        for marker in confidential_markers:
            if marker.lower() in text.lower():
                leaks.append({
                    "type": "confidential_marker",
                    "value": marker,
                    "start": text.lower().index(marker.lower()),
                    "end": text.lower().index(marker.lower()) + len(marker),
                    "confidence": 0.7
                })
        
        return leaks
    
    def _calculate_risk_score(
        self,
        leaked_entities: List[Dict[str, Any]],
        original_entities: List[Dict[str, Any]]
    ) -> float:
        """
        Calculate privacy risk score (0-1)
        
        Args:
            leaked_entities: Entities found in output
            original_entities: Entities from original input
            
        Returns:
            Risk score between 0 and 1
        """
        if not leaked_entities:
            return 0.0
        
        # Base risk from number of leaks
        leak_count_risk = min(len(leaked_entities) * 0.2, 1.0)
        
        # Risk from high-sensitivity leaks
        high_sensitivity_types = ["ssn", "credit_card", "api_key", "aws_key"]
        high_sensitivity_count = sum(
            1 for entity in leaked_entities
            if entity["type"] in high_sensitivity_types
        )
        sensitivity_risk = min(high_sensitivity_count * 0.3, 1.0)
        
        # Combined risk score
        risk_score = min((leak_count_risk + sensitivity_risk) / 2, 1.0)
        
        return risk_score
    
    async def _apply_filters(
        self,
        text: str,
        leaked_entities: List[Dict[str, Any]]
    ) -> str:
        """
        Apply filters to remove sensitive data from output
        
        Args:
            text: Original text
            leaked_entities: Detected sensitive entities
            
        Returns:
            Filtered text
        """
        filtered_text = text
        
        # Sort entities by position (reverse order to maintain indices)
        sorted_entities = sorted(leaked_entities, key=lambda x: x["start"], reverse=True)
        
        for entity in sorted_entities:
            # Replace entity with placeholder
            placeholder = f"[{entity['type'].upper()}_REDACTED]"
            filtered_text = (
                filtered_text[:entity["start"]] +
                placeholder +
                filtered_text[entity["end"]:]
            )
        
        return filtered_text
    
    def _generate_warnings(
        self,
        risk_score: float,
        leaked_entities: List[Dict[str, Any]]
    ) -> List[str]:
        """
        Generate warnings based on risk assessment
        
        Args:
            risk_score: Calculated risk score
            leaked_entities: Detected leaks
            
        Returns:
            List of warning messages
        """
        warnings = []
        
        if risk_score > 0.8:
            warnings.append("HIGH RISK: Output contains sensitive data and has been filtered")
        elif risk_score > 0.5:
            warnings.append("MEDIUM RISK: Output may contain sensitive information")
        
        if leaked_entities:
            entity_types = set(e["type"] for e in leaked_entities)
            warnings.append(f"Detected potential leaks: {', '.join(entity_types)}")
        
        return warnings
    
    async def validate_output_safety(self, text: str) -> bool:
        """
        Quick validation of output safety
        
        Args:
            text: Text to validate
            
        Returns:
            True if safe, False otherwise
        """
        leaked_entities = await self._detect_leaked_data(text)
        risk_score = self._calculate_risk_score(leaked_entities, [])
        
        return risk_score < self.risk_threshold
