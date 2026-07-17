from agents import ProductionAgent

agent = ProductionAgent()

questions = [
    "Hello!",
    "What is LangGraph?",
    "Explain RAG in simple terms.",
    "Write a Python function to reverse a string.",
    "Who won the FIFA World Cup in 2022?",
]

for q in questions:
    print("=" * 80)
    print(f"Question: {q}")

    result = agent.invoke(q)

    print(f"Model Used: {result['model_used']}")
    print(f"Error     : {result['error']}")
    print(f"Response  :\n{result['response']}")
    print()