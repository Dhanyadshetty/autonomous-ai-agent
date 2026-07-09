from fastapi import FastAPI, HTTPException

from app.executor import execute_plan
from app.models import AgentRequest, AgentResponse
from app.planner import generate_plan
from app.word_generator import create_word_document

app = FastAPI(
    title="Autonomous AI Agent",
    description="AI Agent that plans tasks, executes them, and generates a Word document.",
    version="1.0.0"
)


@app.post("/agent", response_model=AgentResponse)
def run_agent(request: AgentRequest):
    """
    Execute the autonomous AI agent workflow.
    """

    try:
        # Step 1: Generate execution plan
        tasks = generate_plan(request.request)

        # Step 2: Execute the plan
        results = execute_plan(tasks, request.request)

        document = results.get("document", "")
        assumptions = results.get("assumptions")

        # Combine assumptions with the generated document
        content = ""

        if assumptions:
            content += "Assumptions\n"
            content += assumptions
            content += "\n\n"

        content += document

        # Step 3: Generate the Word document
        output_file = create_word_document(
            title="Generated Business Document",
            content=content
        )

        # Step 4: Return response
        return AgentResponse(
            tasks=tasks,
            document=document,
            assumptions=assumptions,
            output_file=output_file
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )