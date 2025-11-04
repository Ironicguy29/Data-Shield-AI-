"""
Example usage of DataShield LLM API
"""

import requests
import json

# API endpoint
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test if the API is running"""
    print("🔍 Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_text_analysis():
    """Test sensitive data detection"""
    print("🔍 Testing text analysis...")
    
    # Sample text with sensitive data
    text = """
    Hi, my name is John Doe and my email is john.doe@example.com.
    My phone number is 555-123-4567 and my SSN is 123-45-6789.
    I live at 123 Main St, New York, NY.
    My credit card number is 4532-1234-5678-9010.
    """
    
    response = requests.post(
        f"{BASE_URL}/api/v1/analyze",
        params={"text": text}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_protected_llm_request():
    """Test full protected LLM processing"""
    print("🛡️ Testing protected LLM request...")
    
    # Sample request with sensitive data
    request_data = {
        "prompt": "My name is Alice Johnson and my email is alice@company.com. Can you help me analyze this customer data?",
        "user_id": "user_12345",
        "llm_provider": "openai",
        "model": "gpt-4-turbo-preview",
        "max_tokens": 500,
        "temperature": 0.7
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/process",
        json=request_data
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print("✅ Processing successful!")
        print(f"\nEntities Masked: {len(result['entities_masked'])}")
        print(f"Risk Score: {result['risk_score']:.2f}")
        print(f"Audit ID: {result['audit_id']}")
        print(f"\nLLM Response:\n{result['response']}")
        print(f"\nMetadata: {json.dumps(result['metadata'], indent=2)}")
    else:
        print(f"❌ Error: {response.text}\n")

def test_high_risk_content():
    """Test with high-risk content"""
    print("⚠️ Testing high-risk content...")
    
    request_data = {
        "prompt": """
        CONFIDENTIAL: 
        Patient John Smith (SSN: 123-45-6789) 
        Credit Card: 4532-1234-5678-9010
        Email: patient@hospital.com
        Phone: 555-123-4567
        Internal Only - Do Not Share
        """,
        "user_id": "user_67890",
        "llm_provider": "openai"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/v1/process",
        json=request_data
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"✅ High-risk content processed safely!")
        print(f"Risk Score: {result['risk_score']:.2f}")
        print(f"Entities Masked: {len(result['entities_masked'])}")
        print(f"Output Filtered: {result['metadata'].get('output_filtered', False)}\n")
    else:
        print(f"❌ Error: {response.text}\n")

if __name__ == "__main__":
    print("=" * 60)
    print("DataShield LLM - API Test Suite")
    print("=" * 60)
    print()
    
    try:
        # Run tests
        test_health_check()
        test_text_analysis()
        test_protected_llm_request()
        test_high_risk_content()
        
        print("=" * 60)
        print("✅ All tests completed!")
        print("=" * 60)
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to API")
        print("Make sure the backend is running: python backend/main.py")
    except Exception as e:
        print(f"❌ Error: {str(e)}")
