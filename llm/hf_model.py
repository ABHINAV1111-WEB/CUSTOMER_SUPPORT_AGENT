from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

__all__ = ['query_local_llm']

# Load once at module level
model_name = "google/flan-t5-small"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def query_local_llm(prompt: str, max_tokens: int = 128) -> str:
    inputs= tokenizer(prompt, return_tensors= "pt", truncation= True)
    outputs= model.generate(**inputs, max_new_tokens= max_tokens)
    return tokenizer.decode(outputs[0], skip_special_tokens= True)