from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse # used to return json-formatted error responses.
from day_12exceptions import day_12exception

day_12app = FastAPI()

# Global Exception Handlers
@day_12app.exception_handler(day_12exception)
async def app_exception_handler(request: Request, exc: day_12exception):
    """Handle our custom AppException."""
    return JSONResponse(
        status_code=exc.status, #Sets http status code to what is in the exception
        content={"error": {"message": exc.message, "status": exc.status}}
    )

@day_12app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle FastAPI HTTPException."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": {"message": exc.detail, "status": exc.status_code}}
    )

#this is needed fotr a consistent json error
@day_12app.exception_handler(404) #404 is raised by fastapi when a routethatdoes not exist iss seached for
async def not_found_handler(request: Request, exc):
    """Catch-all for routes that don't exist (404)."""
    return JSONResponse(
        status_code=404,
        content={"error": {"message": "Resource not found", "status": 404}}
    )

@day_12app.exception_handler(Exception) #just in case
async def generic_exception_handler(request: Request, exc: Exception):
    """Catch any unhandled exception (prevents crash)."""
    # Log the full error for debugging (optional)
    print(f"Unhandled error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"error": {"message": "Internal server error", "status": 500}}
    )

@day_12app.get("/")
async def root():
    return {"message": "Hello World"}

@day_12app.get("/bad")
async def bad_request(name: str = None):
    """Trigger a 400 if 'name' is missing."""
    if not name:
        raise day_12exception(message="Name is required", status=400)
    return {"message": f"Hello {name}"}

@day_12app.get("/server-error")
async def server_error():
    """Simulate an unexpected crash (will be caught by generic handler)."""
    raise ValueError("Something went terribly wrong!")