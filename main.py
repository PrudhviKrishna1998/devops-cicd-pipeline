from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="DevOps CI/CD Demo API",
    description="A small API used to demonstrate containerization and CI/CD automation.",
    version="1.0.0",
)


class HealthResponse(BaseModel):
    status: str
    service: str


class CalculationRequest(BaseModel):
    first_number: float = Field(..., description="First number")
    second_number: float = Field(..., description="Second number")


class CalculationResponse(BaseModel):
    result: float


@app.get("/", tags=["General"])
def root() -> dict[str, str]:
    return {
        "message": "Welcome to the DevOps CI/CD Demo API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
def health() -> HealthResponse:
    return HealthResponse(status="healthy", service="devops-cicd-demo-api")


@app.post("/calculate/add", response_model=CalculationResponse, tags=["Calculator"])
def add_numbers(request: CalculationRequest) -> CalculationResponse:
    return CalculationResponse(
        result=request.first_number + request.second_number
    )
