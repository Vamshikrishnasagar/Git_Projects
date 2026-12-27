from fastapi import FastAPI, Header, HTTPException

app = FastAPI()
API_KEY = "123456abcdef"

users_api_key = [
    {
        "userid": 1,
        "age": 25,
        "salary": 50000,
        "company": "ABC",
        "dob": "1999-01-01"
    }
]

@app.get("/users_api_key")
def get_users(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return users_api_key