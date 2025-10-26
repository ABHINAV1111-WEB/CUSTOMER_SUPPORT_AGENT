from typing import Dict
from schemas.faq_schema import FAQResponse
from llm.hf_model import query_local_llm

faq_data: Dict[str, FAQResponse] = {
    "atm pin reset": FAQResponse(
        question="atm pin reset",
        answer="You can reset your ATM PIN via net banking or by visiting your nearest branch.",
        category="ATM"
    ),
    "account opening": FAQResponse(
        question="account opening",
        answer="To open an account, please visit our nearest branch with valid ID and address proof.",
        category="Account Opening"
    ),
    "net banking activation": FAQResponse(
        question="net banking activation",
        answer="You can activate net banking by registering online or visiting your branch.",
        category="Net Banking"
    )
}

def answer_faq(query: str) -> FAQResponse:
    for key in faq_data:
        if key in query.lower():
            return faq_data[key]

    # Use Hugging Face model if no match
    prompt = f"""You are a helpful and professional bank support agent. Answer the customer's question clearly, politely, and in one complete sentence.


Customer: {query}
Answer:"""

    answer = query_local_llm(prompt)

    return FAQResponse(
        question=query,
        answer=answer,
        category="General"
    )