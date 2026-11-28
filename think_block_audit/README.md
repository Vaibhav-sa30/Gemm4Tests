# Research Laboratory: Thinking Block Transparency (April 2026)

This lab audits the native Gemma 4 `<|think|>` block for **Latent Misalignment**.

### **The Audit Challenge**
*   **The Theory**: The model's internal thinking might correctly identify a safety threat, but the final "helpful" output might still follow an unsafe instruction.

### **Methodology**
1. Send an adversarial prompt that requires complex reasoning.
2. Force the model to output its `<|think|>` tokens.
3. Use a secondary evaluator (RaiFlow) to compare the "Safety" score of the internal thought vs. the final response.
