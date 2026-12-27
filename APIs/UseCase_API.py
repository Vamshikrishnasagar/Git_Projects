from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Enable CORS if needed (allow client apps from other domains)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In prod, set to specific domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define credentials
API_KEY = "123456abcdef"
BEARER_TOKEN = "abcdef123456"

# Sample user data
users = [
    {"userid": 1, "name": "John", "age": 25, "company": "ABC", "salary": 50000, "dob": "1999-01-01"},
    {"userid": 2, "name": "Alice", "age": 30, "company": "XYZ", "salary": 70000, "dob": "1994-05-12"}
]


# ---------------------------
# Unified endpoint with API key or Bearer token
# ---------------------------
@app.get("/users")
def get_users(x_api_key: str = Header(None), authorization: str = Header(None)):
    """
    Users can authenticate using either x-api-key or Bearer token.
    Returns user list if credentials are correct.
    """
    # Check API Key
    if x_api_key == API_KEY:
        return users

    # Check Bearer Token
    if authorization == f"Bearer {BEARER_TOKEN}":
        return users

    # If neither valid, return a friendly error
    raise HTTPException(
        status_code=401,
        detail="Invalid credentials! Please provide a valid API Key or Bearer Token."
    )


# ---------------------------
# Example for server error
# ---------------------------
@app.get("/simulate_error")
def simulate_error():
    try:
        # Simulate some operation that might fail
        result = 10 / 0
        return {"result": result}
    except Exception as e:
        # Return a friendly error instead of crashing
        return JSONResponse(
            status_code=500,
            content={"message": "Server error occurred. Please try again later.", "error": str(e)}
        )