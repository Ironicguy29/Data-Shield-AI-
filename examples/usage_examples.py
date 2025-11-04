"""
Example: Using DataShield LLM as a Python library
"""

import sys
import os
import asyncio

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.services.data_detection import DataDetectionService
from backend.services.embedding_sanitization import EmbeddingSanitizationService
from backend.services.output_filtering import OutputFilteringService

async def example_data_detection():
    """Example: Detect and mask sensitive data"""
    print("=" * 60)
    print("Example 1: Data Detection and Masking")
    print("=" * 60)
    
    service = DataDetectionService()
    
    # Sample text with sensitive information
    text = """
    Hello, my name is Dr. Sarah Mitchell. 
    You can reach me at sarah.mitchell@hospital.com or call 555-987-6543.
    My patient ID is 123-45-6789.
    I'm located at 456 Medical Center Dr, Boston, MA.
    """
    
    print(f"\nOriginal Text:\n{text}\n")
    
    # Detect and mask
    result = await service.detect_and_mask(text)
    
    print(f"Masked Text:\n{result['masked_text']}\n")
    print(f"Entities Detected: {result['entity_count']}")
    for entity in result['entities']:
        print(f"  - {entity['entity_type']}: {entity['text']} → {entity['masked_value']}")
    print()

async def example_embedding_sanitization():
    """Example: Sanitize embeddings"""
    print("=" * 60)
    print("Example 2: Embedding Sanitization")
    print("=" * 60)
    
    service = EmbeddingSanitizationService()
    
    # Sample embedding (normally from an embedding model)
    sample_embedding = [0.1, 0.2, 0.3, 0.4, 0.5] * 10  # 50-dimensional
    
    print(f"\nOriginal Embedding (first 10 dims): {sample_embedding[:10]}\n")
    
    # Sanitize
    result = await service.sanitize(sample_embedding)
    
    print(f"Sanitization Result:")
    print(f"  - Original Shape: {result['original_shape']}")
    print(f"  - Noise Level: {result['noise_level']}")
    print(f"  - Encrypted: {result['encrypted']}")
    print(f"  - Dimension: {result['metadata']['dimension']}")
    print(f"  - Encrypted Data (truncated): {result['sanitized_embeddings'][:50]}...\n")

async def example_output_filtering():
    """Example: Filter LLM output"""
    print("=" * 60)
    print("Example 3: Output Filtering")
    print("=" * 60)
    
    service = OutputFilteringService()
    
    # Sample LLM output that might contain sensitive data
    output = """
    Based on the patient data, I can see that the SSN is 123-45-6789 
    and the credit card ending in 9010 was used for payment.
    The email address alice@company.com should be contacted.
    """
    
    print(f"\nOriginal Output:\n{output}\n")
    
    # Filter output
    result = await service.filter_output(output, original_entities=[])
    
    print(f"Filtered Output:\n{result['filtered_text']}\n")
    print(f"Risk Score: {result['risk_score']:.2f}")
    print(f"Was Filtered: {result['was_filtered']}")
    print(f"Leaked Entities: {len(result['leaked_entities'])}")
    
    if result['warnings']:
        print(f"\nWarnings:")
        for warning in result['warnings']:
            print(f"  ⚠️  {warning}")
    print()

async def example_full_pipeline():
    """Example: Complete privacy protection pipeline"""
    print("=" * 60)
    print("Example 4: Full Privacy Protection Pipeline")
    print("=" * 60)
    
    # Initialize services
    detection_service = DataDetectionService()
    output_service = OutputFilteringService()
    
    # Original user input
    user_input = """
    I need help analyzing financial data for John Smith.
    His SSN is 123-45-6789 and email is john@finance.com.
    The transaction used credit card 4532-1234-5678-9010.
    """
    
    print(f"\n1. Original User Input:\n{user_input}\n")
    
    # Step 1: Detect and mask input
    print("2. Detecting and masking sensitive data...")
    detection_result = await detection_service.detect_and_mask(user_input)
    
    print(f"\n   Masked Input:\n{detection_result['masked_text']}\n")
    print(f"   Entities Masked: {detection_result['entity_count']}")
    
    # Step 2: Simulate LLM processing (would normally call LLM API)
    print("\n3. Processing through LLM (simulated)...")
    llm_response = f"I can help analyze the data for [PERSON]. The information has been processed securely."
    
    print(f"\n   LLM Response:\n{llm_response}\n")
    
    # Step 3: Filter output
    print("4. Filtering output for privacy risks...")
    filter_result = await output_service.filter_output(
        llm_response,
        detection_result['entities']
    )
    
    print(f"\n   Final Output:\n{filter_result['filtered_text']}\n")
    print(f"   Risk Score: {filter_result['risk_score']:.2f}")
    print(f"   Safe to deliver: {'✅ Yes' if filter_result['risk_score'] < 0.8 else '❌ No'}\n")

async def main():
    """Run all examples"""
    print("\n🛡️  DataShield LLM - Usage Examples\n")
    
    await example_data_detection()
    await example_embedding_sanitization()
    await example_output_filtering()
    await example_full_pipeline()
    
    print("=" * 60)
    print("✅ All examples completed!")
    print("=" * 60)

if __name__ == "__main__":
    # Set up environment
    os.environ.setdefault("ENCRYPTION_KEY", "demo-encryption-key-change-in-production")
    os.environ.setdefault("LOG_ENCRYPTION_ENABLED", "True")
    
    # Run examples
    asyncio.run(main())
