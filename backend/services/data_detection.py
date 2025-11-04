"""
Data Detection Service using Presidio
Context-aware sensitive data detection and masking
"""

from typing import Dict, List, Any
import asyncio
import re

try:
    from presidio_analyzer import AnalyzerEngine, RecognizerRegistry
    from presidio_anonymizer import AnonymizerEngine
    from presidio_anonymizer.entities import OperatorConfig
    PRESIDIO_AVAILABLE = True
except ImportError:
    PRESIDIO_AVAILABLE = False
    print("⚠️  Presidio not available, using regex-based detection")


class DataDetectionService:
    """AI-powered context-aware data detection and masking"""
    
    def __init__(self):
        """Initialize Presidio analyzer and anonymizer"""
        if PRESIDIO_AVAILABLE:
            try:
                self.analyzer = AnalyzerEngine()
                self.anonymizer = AnonymizerEngine()
                self.use_presidio = True
            except Exception as e:
                print(f"⚠️  Failed to initialize Presidio: {e}")
                self.use_presidio = False
                self._init_regex_patterns()
        else:
            self.use_presidio = False
            self._init_regex_patterns()
            
        self.supported_entities = [
            "PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "CREDIT_CARD",
            "IBAN_CODE", "IP_ADDRESS", "US_SSN", "MEDICAL_LICENSE",
            "US_PASSPORT", "US_DRIVER_LICENSE", "CRYPTO", "DATE_TIME",
            "LOCATION", "NRP", "URL"
        ]
    
    def _init_regex_patterns(self):
        """Initialize regex patterns for fallback detection"""
        self.patterns = {
            "EMAIL_ADDRESS": re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
            "PHONE_NUMBER": re.compile(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'),
            "US_SSN": re.compile(r'\b\d{3}-\d{2}-\d{4}\b'),
            "CREDIT_CARD": re.compile(r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b'),
            "IP_ADDRESS": re.compile(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b'),
        }
        
    async def detect_and_mask(self, text: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Detect sensitive data and mask it
        
        Args:
            text: Input text to analyze
            context: Additional context for better detection
            
        Returns:
            Dictionary with masked text and detected entities
        """
        if self.use_presidio:
            return await self._detect_with_presidio(text)
        else:
            return await self._detect_with_regex(text)
    
    async def _detect_with_presidio(self, text: str) -> Dict[str, Any]:
        """Use Presidio for detection"""
        # Run analysis in thread pool to avoid blocking
        loop = asyncio.get_event_loop()
        results = await loop.run_in_executor(
            None,
            lambda: self.analyzer.analyze(
                text=text,
                language='en',
                entities=self.supported_entities,
                score_threshold=0.7
            )
        )
        
        # Create anonymizer operators
        operators = {
            "DEFAULT": OperatorConfig("mask", {"masking_char": "*", "chars_to_mask": 100, "from_end": False}),
            "PHONE_NUMBER": OperatorConfig("mask", {"masking_char": "*", "chars_to_mask": 10, "from_end": True}),
            "EMAIL_ADDRESS": OperatorConfig("mask", {"masking_char": "*", "chars_to_mask": 5, "from_end": False}),
            "CREDIT_CARD": OperatorConfig("replace", {"new_value": "[CREDIT_CARD]"}),
            "US_SSN": OperatorConfig("replace", {"new_value": "[SSN]"}),
            "PERSON": OperatorConfig("replace", {"new_value": "[PERSON]"}),
        }
        
        # Anonymize the text
        anonymized_result = await loop.run_in_executor(
            None,
            lambda: self.anonymizer.anonymize(
                text=text,
                analyzer_results=results,
                operators=operators
            )
        )
        
        # Format detected entities
        detected_entities = []
        for result in results:
            detected_entities.append({
                "entity_type": result.entity_type,
                "text": text[result.start:result.end],
                "start": result.start,
                "end": result.end,
                "score": result.score,
                "masked_value": self._get_masked_value(result.entity_type)
            })
        
        return {
            "masked_text": anonymized_result.text,
            "entities": detected_entities,
            "items": anonymized_result.items,
            "entity_count": len(results)
        }
    
    async def _detect_with_regex(self, text: str) -> Dict[str, Any]:
        """Fallback regex-based detection"""
        detected_entities = []
        masked_text = text
        offset = 0
        
        # Sort patterns by position to maintain text integrity
        all_matches = []
        for entity_type, pattern in self.patterns.items():
            for match in pattern.finditer(text):
                all_matches.append({
                    "entity_type": entity_type,
                    "text": match.group(),
                    "start": match.start(),
                    "end": match.end(),
                    "score": 0.9,
                    "masked_value": self._get_masked_value(entity_type)
                })
        
        # Sort by position (reverse to maintain indices)
        all_matches.sort(key=lambda x: x["start"], reverse=True)
        
        # Mask the text
        for match in all_matches:
            masked_text = (
                masked_text[:match["start"]] +
                match["masked_value"] +
                masked_text[match["end"]:]
            )
            detected_entities.append(match)
        
        return {
            "masked_text": masked_text,
            "entities": detected_entities,
            "items": [],
            "entity_count": len(detected_entities)
        }
    
    def _get_masked_value(self, entity_type: str) -> str:
        """Get appropriate masked value for entity type"""
        mask_map = {
            "CREDIT_CARD": "[CREDIT_CARD]",
            "US_SSN": "[SSN]",
            "PERSON": "[PERSON]",
            "EMAIL_ADDRESS": "[EMAIL]",
            "PHONE_NUMBER": "[PHONE]",
            "LOCATION": "[LOCATION]",
            "ORGANIZATION": "[ORGANIZATION]",
            "IP_ADDRESS": "[IP_ADDRESS]",
        }
        return mask_map.get(entity_type, f"[{entity_type}]")
    
    async def detect_custom_patterns(self, text: str, patterns: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Detect custom patterns in text
        
        Args:
            text: Input text
            patterns: List of custom patterns to detect
            
        Returns:
            List of detected custom patterns
        """
        # This can be extended to support custom regex patterns
        # and industry-specific sensitive data types
        custom_detections = []
        
        for pattern in patterns:
            # Implement custom pattern matching logic here
            pass
        
        return custom_detections
