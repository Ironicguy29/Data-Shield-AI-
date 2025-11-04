"""
Quick Start Script for DataShield LLM
Run this to see the system in action immediately
"""

import os
import sys

# Set up demo environment variables
os.environ["ENCRYPTION_KEY"] = "demo-key-123"
os.environ["LOG_ENCRYPTION_ENABLED"] = "True"
os.environ["HOST"] = "localhost"
os.environ["PORT"] = "8000"

print("""
╔═══════════════════════════════════════════════════════════╗
║           🛡️  DataShield LLM - Quick Start Demo          ║
╚═══════════════════════════════════════════════════════════╝

This demo shows how DataShield LLM protects sensitive data
in AI applications.

""")

import asyncio
from backend.services.data_detection import DataDetectionService
from backend.services.output_filtering import OutputFilteringService

async def demo():
    print("=" * 60)
    print("DEMO: Privacy Protection in Action")
    print("=" * 60)
    print()
    
    # Initialize services
    detection_service = DataDetectionService()
    output_service = OutputFilteringService()
    
    # Example 1: Healthcare scenario
    print("📋 Scenario: Healthcare AI Assistant")
    print("-" * 60)
    
    patient_query = """
    I need to schedule an appointment for my patient John Doe.
    His date of birth is 03/15/1985, SSN is 123-45-6789.
    Contact him at john.doe@email.com or 555-123-4567.
    He has insurance ID: ABC-12345-XYZ.
    """
    
    print(f"\n🔓 BEFORE DataShield (Exposed):")
    print(patient_query)
    
    # Detect and mask
    result = await detection_service.detect_and_mask(patient_query)
    
    print(f"\n🔒 AFTER DataShield (Protected):")
    print(result['masked_text'])
    
    print(f"\n✅ Protection Summary:")
    print(f"   • Entities Detected: {result['entity_count']}")
    for entity in result['entities'][:5]:  # Show first 5
        print(f"   • {entity['entity_type']}: Protected ✓")
    
    print("\n" + "=" * 60)
    
    # Example 2: Financial scenario
    print("\n📋 Scenario: Financial Data Processing")
    print("-" * 60)
    
    financial_query = """
    Process payment for Alice Johnson.
    Credit Card: 4532-1234-5678-9010
    CVV: 123, Exp: 12/25
    Email: alice.j@company.com
    Account: 9876543210
    """
    
    print(f"\n🔓 BEFORE DataShield (Exposed):")
    print(financial_query)
    
    result2 = await detection_service.detect_and_mask(financial_query)
    
    print(f"\n🔒 AFTER DataShield (Protected):")
    print(result2['masked_text'])
    
    print(f"\n✅ Protection Summary:")
    print(f"   • Entities Detected: {result2['entity_count']}")
    print(f"   • Risk Level: {'HIGH' if result2['entity_count'] > 3 else 'MEDIUM'}")
    
    print("\n" + "=" * 60)
    
    # Example 3: Output filtering
    print("\n📋 Scenario: LLM Output Filtering")
    print("-" * 60)
    
    risky_output = """
    Based on the data, the patient's SSN is 123-45-6789 and 
    their credit card number is 4532-1234-5678-9010.
    You can email them at patient@hospital.com.
    """
    
    print(f"\n⚠️  Potentially Risky LLM Output:")
    print(risky_output)
    
    filter_result = await output_service.filter_output(risky_output, [])
    
    print(f"\n✅ After Output Filtering:")
    print(filter_result['filtered_text'])
    
    print(f"\n📊 Risk Assessment:")
    print(f"   • Risk Score: {filter_result['risk_score']:.2f} / 1.0")
    print(f"   • Sensitive Data Leaked: {len(filter_result['leaked_entities'])} items")
    print(f"   • Output Modified: {'Yes' if filter_result['was_filtered'] else 'No'}")
    
    if filter_result['warnings']:
        print(f"\n   Warnings:")
        for warning in filter_result['warnings']:
            print(f"   ⚠️  {warning}")
    
    print("\n" + "=" * 60)
    print("\n✅ Demo Complete!")
    print("\n💡 Key Takeaways:")
    print("   1. Sensitive data is automatically detected and masked")
    print("   2. Context-aware protection goes beyond simple PII")
    print("   3. Output filtering prevents data leaks in LLM responses")
    print("   4. All processing is logged securely for compliance")
    print("\n📖 Next Steps:")
    print("   • Run the full API: python backend/main.py")
    print("   • Try the examples: python examples/usage_examples.py")
    print("   • Test the API: python examples/test_api.py")
    print("   • Read the docs: README.md")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    print("⏳ Loading DataShield LLM components...\n")
    asyncio.run(demo())
