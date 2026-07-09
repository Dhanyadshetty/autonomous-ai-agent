from pydantic import BaseModel


class AgentRequest(BaseModel):
    """
    Request model for the autonomous agent.
    """

    request: str


class AgentResponse(BaseModel):
    """
    Response returned by the autonomous agent.
    """

    tasks: list[str]
    document: str
    assumptions: str | None = None
    output_file: str