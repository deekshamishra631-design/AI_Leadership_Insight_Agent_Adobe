import json
from app.rag_engine import load_rag_chain

def run_evaluation():
    chain = load_rag_chain()

    with open("validation/sample_questions.json") as f:
        questions = json.load(f)

    results = []

    for q in questions:
        response = chain.invoke({"query": q["question"]})
        results.append({
            "question": q["question"],
            "answer": response["result"]
        })

    with open("outputs/evaluation_results.json", "w") as f:
        json.dump(results, f, indent=4)

    print("✅ Evaluation complete.")

if __name__ == "__main__":
    run_evaluation()