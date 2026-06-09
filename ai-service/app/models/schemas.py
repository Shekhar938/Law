from pydantic import BaseModel, Field

class AskRequest(BaseModel):
    query: str = Field(..., description="The user's legal question")
    session_id: str | None = Field(None, description="Optional session ID for chat history")

class AskResponse(BaseModel):
    answer: str
    confidence: float
    sources_used: int
    verified: bool

class SummarizeCaseRequest(BaseModel):
    case_id: str
    case_text: str | None = None

class SummarizeCaseResponse(BaseModel):
    facts: str
    issues: list[str]
    judgment: str
    ratio_decidendi: str

class CompareLawsRequest(BaseModel):
    law_a: str
    law_b: str

class CompareLawsResponse(BaseModel):
    comparison: str
