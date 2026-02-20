from fastapi import FastAPI
from .models import UserCreate
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import Request
from fastapi import HTTPException
from datetime import datetime, timedelta
from .app_limiter import check_rate_limit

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

    check_rate_limit(payload.email)

    return {
        'email': payload.email,
        'message': 'user created'
    }