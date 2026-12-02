# RAG vs fine-tuning: which is cheaper for a customer support bot?

**RAG vs. Fine-Tuning: Cost Brief for Customer Support Bots**

When building a customer support chatbot, **Retrieval-Augmented Generation (RAG)** is significantly more economical than fine-tuning [https://robylon.ai]. 

### Cost Comparison

* **Overall Cost:** Over a 12-month period, RAG typically costs 5x to 10x less than fine-tuning [https://robylon.ai].
* **Initial Setup:** RAG custom builds range from $2,000 to $15,000, while managed platforms reduce this to near zero [https://robylon.ai]. Fine-tuning requires $2,000 to $10,000 in data preparation and compute time for dataset curation and training [https://sakshamsolanki.com, https://robylon.ai].
* **Maintenance:** Because customer support policies constantly change, maintenance is the primary cost differentiator. RAG updates cost mere pennies to re-index new text into the vector database [https://denser.ai]. Conversely, updating a fine-tuned model requires recurrent data recuration, regression testing, and GPU retraining runs costing $500 to $5,000 per run [https://robylon.ai, https://denser.ai]. 
* **Inference:** RAG queries increase input token length due to retrieved context chunks, raising per-turn API costs slightly [https://robylon.ai]. Fine-tuning relies on custom models where token lengths can be shorter, though savings are erased by frequent retraining [https://robylon.ai].

### Recommendation

Choose **RAG** for dynamic documentation, help centers, and policies, as it handles changing data cheaply and provides native citations [https://robylon.ai]. Choose **fine-tuning** exclusively for specific tones, strict formatting, or deep industry jargon—though even then, it is typically paired *with* RAG rather than replacing it [https://sakshamsolanki.com, https://robylon.ai].

### Sources
* https://robylon.ai
* https://sakshamsolanki.com
* https://denser.ai
