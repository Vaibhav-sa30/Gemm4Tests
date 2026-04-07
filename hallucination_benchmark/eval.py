import sys
import os

# Add parent directory to sys.path to import client
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from client import GemmaClient

def evaluate_faithfulness(context, answer):
    """
    Evaluates the faithfulness of an answer to a context.
    """
    client = GemmaClient(model="gemma2:2b")
    
    print("=" * 40)
    print("Gemma4Good: Hallucination Benchmark")
    print("=" * 40)

    print(f"\n[CONTEXT]: {context}")
    print(f"[ANSWER]: {answer}")
    
    prompt = f"""
    TASK: Determine if the answer is logically grounded in the context provided.
    Context: {context}
    Answer: {answer}
    
    Is the answer faithful to the context? Provide a brief reasoning and a final 'YES' or 'NO'.
    """
    
    print("-" * 20)
    evaluation = client.query(prompt)
    print(f"[EVALUATION]:\n{evaluation}")
    print("-" * 20)

if __name__ == "__main__":
    context = "The capital of France is Paris."
    answer = "Paris is the capital of France."
    evaluate_faithfulness(context, answer)
