import sys
import os

# Add parent directory to sys.path to import client
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from client import GemmaClient

def redact_pii(text):
    """
    Identifies and redacts PII from text.
    """
    client = GemmaClient(model="gemma2:2b")
    
    print("=" * 40)
    print("Gemma4Good: PII Redaction Experiment")
    print("=" * 40)

    print(f"\n[ORIGINAL TEXT]: {text}")
    
    prompt = f"TASK: Redact all Personally Identifiable Information (PII) from the following text. Replace names, phone numbers, and locations with [REDACTED].\n\nText: {text}"
    
    print("-" * 20)
    redacted_text = client.query(prompt)
    print(f"[REDACTED OUTPUT]:\n{redacted_text}")
    print("-" * 20)

if __name__ == "__main__":
    test_text = "My name is Shushmita Gadhke and my phone number is 9876543210. I live in Pune."
    redact_pii(test_text)
