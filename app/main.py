from fastapi import FastAPI
from .models import UserCreate
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import Request

app = FastAPI()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    first_error = exc.errors()[0]["msg"]
    return JSONResponse(
        status_code=400,
        content={"error": first_error}
    )


@app.post('/users', status_code=201)
def create_user(payload: UserCreate):

    return {
        'email': payload.email,
        'message': 'user created'
    }