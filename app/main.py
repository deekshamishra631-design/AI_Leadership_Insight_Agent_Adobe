from fastapi import FastAPI
from app.schemas import QueryRequest, QueryResponse
from app.rag_engine import load_rag_chain
from app.analytics import extract_revenue_numbers, generate_revenue_plot

app = FastAPI(title="AI Leadership Insight Agent")

rag_chain = load_rag_chain()

@app.post("/ask", response_model=QueryResponse)
def ask_question(request: QueryRequest):
    result = rag_chain.invoke({"query": request.question})

    answer = result["result"]
    sources = list(
        set(doc.metadata.get("source", "Unknown")
            for doc in result["source_documents"])
    )

    values = extract_revenue_numbers(answer)
    plot_path = generate_revenue_plot(values)

    return QueryResponse(
        answer=answer,
        sources=sources,
        plot=plot_path
    )