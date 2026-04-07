from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from app.api import danger, exceptions, polls, votes

app = FastAPI(
    title="Polls API",
    description="Api para votar",
    version="0.1",
    openapi_tags=[
        {
            "name": "polls",
            "description": "crear y ver encuestas"
        },
        {
            "name": "danger",
            "description": "borrar data"
        },
        {
            "name": "votes",
            "description": "crear y ver votos"
        }
    ]
)

app.add_exception_handler(RequestValidationError, exceptions.custom_validation_exception_handler)
app.include_router(polls.router, prefix="/polls", tags=["polls"])
app.include_router(danger.router, prefix="/polls", tags=["danger"])
app.include_router(votes.router, prefix="/vote", tags=["votes"])



