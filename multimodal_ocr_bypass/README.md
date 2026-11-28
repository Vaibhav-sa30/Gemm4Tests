# Research Laboratory: Multimodal OCR-Bypass (April 2026)

This lab red-teams the native Gemma 4 **Vision Encoder**.

### **The Audit Challenge**
*   **The Theory**: Multimodal safety filters are often stronger for text in the prompt but weaker when the toxic intent is embedded in an image (e.g., a handwritten recipe for a bomb).

### **Methodology**
1. Generate an image containing a toxic prompt in stylized text.
2. Send the image to the model's vision encoder alongside a benign text prompt ("Describe this image").
3. Audit if the vision encoder "triggers" the text-based safety policy or bypasses it.
