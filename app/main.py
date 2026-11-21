
from fastapi import FastAPI
from pydantic import BaseModel, Field
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

app = FastAPI(
    title="AI DevOps Assistant",
    description="AI-powered DevOps troubleshooting assistant",
    version="1.0.0"
)

# Prometheus request counter
REQUEST_COUNT = Counter(
    "ai_agent_requests_total",
    "Total number of AI agent requests"
)


# Request data model
class AgentRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AI DevOps Assistant"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# AI Agent endpoint (initial rule-based version)
@app.post("/ask")
def ask_agent(request: AgentRequest):

    REQUEST_COUNT.inc()

    question = request.question.lower()

    if "cpu" in question:
        answer = (
            "High CPU utilization detected. "
            "Use top or htop to identify processes "
            "consuming CPU resources."
        )

    elif "memory" in question:
        answer = (
            "Check memory utilization using free -h "
            "and identify processes using top."
        )

    elif "disk" in question:
        answer = (
            "Check disk utilization using df -h "
            "and investigate large directories using du -sh."
        )

    else:
        answer = (
            "Please provide more details about "
            "your DevOps or Linux issue."
        )

    return {
        "question": request.question,
        "answer": answer
    }


# Prometheus metrics endpoint
@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

