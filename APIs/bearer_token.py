from fastapi import FastAPI, Header, HTTPException

app = FastAPI()
BEARER_TOKEN = "abcdef123456"

users_bearer = [
    {
        "userid": 1,
        "age": 25,
        "salary": 50000,
        "company": "ABC",
        "dob": "1999-01-01"
    },
    {
        "userid": 2,
        "age": 30,
        "salary": 70000,
        "company": "XYZ",
        "dob": "1994-05-12"
    }
]

@app.get("/users_api_token")
def get_users(authorization: str = Header(...)):
    """
    Checks if Authorization header contains correct Bearer token.
    """
    if authorization != f"Bearer {BEARER_TOKEN}":
        raise HTTPException(status_code=401, detail="Invalid Bearer Token")
    return users_bearer