from fastapi import FastAPI
from app.routes import agent


app = FastAPI(title="Agentic AI Backend")


# Register routes
app.include_router(agent.router, prefix="/agent", tags=["agent"])


@app.get("/")
def root():
    return {"message": "Agentic AI Backend Running 🚀"}