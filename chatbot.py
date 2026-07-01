from rag_pipeline import generate_code
print("\n🤖 RAG CODE CHATBOT")
print("Type 'exit' to quit.\n")
while True:
    question = input("You: ")
    if question.lower() == "exit":
        break
    answer = generate_code(question)
    print("\nAI:\n")
    print(answer)
    print("\n" + "=" * 70 + "\n")