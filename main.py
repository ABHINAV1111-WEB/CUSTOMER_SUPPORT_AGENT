from tools.faq_tool import answer_faq

def main():
    print("💬 Customer Support Agent (Hugging Face Edition)")
    while True:
        query = input("\nCustomer Query (type 'exit' to quit): ")
        if query.lower() == "exit":
            break
        response = answer_faq(query)
        print(f"\n✅ Answer: {response.answer}\n📂 Category: {response.category}")

if __name__ == "__main__":
    main()