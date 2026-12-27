from fastapi import FastAPI

app = FastAPI()

users = [
    {
        "userid": 1,
        "name": "Jane Smith",
        "age": 25,
        "salary": 50000,
        "company": "ABC",
        "dob": "1999-01-01"
    },
{
        "userid": 2,
        "name": "John Doe",
        "age": 27,
        "salary": 75600,
        "company": "PWD",
        "dob": "1999-01-01"
    },
{
        "userid": 3,
        "name": "Priya Reddy",
        "age": 30,
        "salary": 80000,
        "company": "IBM",
        "dob": "1999-01-01"
    },
    {
        "userid": 4,
        "name": "Rahul Sharma",
        "age": 28,
        "salary": 85000,
        "company": "Google",
        "dob": "1998-05-12"
    },
    {
        "userid": 5,
        "name": "Priya Reddy",
        "age": 26,
        "salary": 72000,
        "company": "Microsoft",
        "dob": "2000-02-18"
    },
    {
        "userid": 6,
        "name": "Arjun Kumar",
        "age": 32,
        "salary": 95000,
        "company": "Amazon",
        "dob": "1994-08-25"
    },
    {
        "userid": 7,
        "name": "Sneha Patel",
        "age": 27,
        "salary": 68000,
        "company": "Infosys",
        "dob": "1999-11-03"
    },
    {
        "userid": 8,
        "name": "Kiran Reddy",
        "age": 29,
        "salary": 78000,
        "company": "TCS",
        "dob": "1997-04-16"
    },
    {
        "userid": 9,
        "name": "Ananya Singh",
        "age": 25,
        "salary": 65000,
        "company": "Wipro",
        "dob": "2001-01-22"
    },
    {
        "userid": 10,
        "name": "Vikram Rao",
        "age": 34,
        "salary": 110000,
        "company": "IBM",
        "dob": "1992-07-14"
    },
    {
        "userid": 11,
        "name": "Meera Nair",
        "age": 30,
        "salary": 88000,
        "company": "Accenture",
        "dob": "1996-09-09"
    },
    {
        "userid": 12,
        "name": "Sai Krishna",
        "age": 28,
        "salary": 82000,
        "company": "Deloitte",
        "dob": "1998-03-27"
    },
    {
        "userid": 13,
        "name": "Divya Sharma",
        "age": 31,
        "salary": 92000,
        "company": "Oracle",
        "dob": "1995-12-05"
    },
    {
        "userid": 14,
        "name": "Rohit Verma",
        "age": 26,
        "salary": 70000,
        "company": "Capgemini",
        "dob": "2000-06-19"
    },
    {
        "userid": 15,
        "name": "Pooja Gupta",
        "age": 29,
        "salary": 76000,
        "company": "Cognizant",
        "dob": "1997-10-11"
    },
    {
        "userid": 16,
        "name": "Nikhil Reddy",
        "age": 33,
        "salary": 105000,
        "company": "Apple",
        "dob": "1993-02-28"
    },
    {
        "userid": 17,
        "name": "Kavya Rao",
        "age": 24,
        "salary": 62000,
        "company": "HCL",
        "dob": "2002-08-07"
    },
    {
        "userid": 18,
        "name": "Aditya Mehta",
        "age": 35,
        "salary": 120000,
        "company": "Cisco",
        "dob": "1991-05-30"
    },
    {
        "userid": 19,
        "name": "Sravani Reddy",
        "age": 27,
        "salary": 74000,
        "company": "Tech Mahindra",
        "dob": "1999-03-15"
    },
    {
        "userid": 20,
        "name": "Varun Kumar",
        "age": 30,
        "salary": 90000,
        "company": "SAP",
        "dob": "1996-11-21"
    },
    {
        "userid": 21,
        "name": "Neha Kapoor",
        "age": 28,
        "salary": 81000,
        "company": "Adobe",
        "dob": "1998-07-08"
    },
    {
        "userid": 22,
        "name": "Manoj Kumar",
        "age": 36,
        "salary": 125000,
        "company": "Intel",
        "dob": "1990-04-13"
    },
    {
        "userid": 23,
        "name": "Aishwarya Rao",
        "age": 25,
        "salary": 67000,
        "company": "Zoho",
        "dob": "2001-09-17"
    },
    {
        "userid": 24,
        "name": "Sandeep Reddy",
        "age": 32,
        "salary": 98000,
        "company": "JPMorgan",
        "dob": "1994-12-24"
    },
    {
        "userid": 25,
        "name": "Harika Sharma",
        "age": 29,
        "salary": 86000,
        "company": "PayPal",
        "dob": "1997-06-02"
    }
]

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["userid"] == user_id:
            return user
    return {"error": "User not found"}


@app.get("/")
def root():
    return {
        "message": "Welcome to the Sample API!",
        "endpoints": {
            "/": "Welcome message and API endpoints",
            "/users": {
                "GET": "Get all users",
                "POST": "Create a new user"
            },
            "/users/{user_id}": {
                "GET": "Get a specific user using path parameter",
                "PUT": "Completely update an existing user",
                "PATCH": "Partially update an existing user",
                "DELETE": "Delete a specific user"
            },
            "/details?userid={userid}": {
                "GET": "Get a specific user using query parameter"
            }
        }
    }


@app.post("/users")
def create_user(user: dict):
    for existing_user in users:
        if existing_user["userid"] == user["userid"]:
            return {"error": "User already exists"}

    users.append(user)
    return {"message": "User added successfully", "user": user}



@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: dict):
    for index, user in enumerate(users):
        if user["userid"] == user_id:
            updated_user["userid"] = user_id
            users[index] = updated_user
            return {"message": "User updated successfully", "user": updated_user}

    return {"error": "User not found"}

from fastapi import HTTPException

@app.get("/details")
def search_users(
    userid: int = None,
    name: str = None,
    age: int = None,
    salary: float = None,
    company: str = None,
    dob: str = None
):
    filters = {
        "userid": userid,
        "name": name,
        "age": age,
        "salary": salary,
        "company": company,
        "dob": dob
    }

    # Remove parameters that were not provided
    filters = {
        key: value for key, value in filters.items()
        if value is not None
    }

    # If no parameters are provided, return all users
    if not filters:
        return users

    for user in users:
        if all(user[key] == value for key, value in filters.items()):
            return user

    raise HTTPException(
        status_code=404,
        detail="No user found matching all the given parameters"
    )



@app.patch("/users/{user_id}")
def partial_update_user(user_id: int, updated_data: dict):
    for user in users:
        if user["userid"] == user_id:
            user.update(updated_data)
            return {"message": "User partially updated successfully", "user": user}

    return {"error": "User not found"}


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for index, user in enumerate(users):
        if user["userid"] == user_id:
            deleted_user = users.pop(index)
            return {"message": "User deleted successfully", "user": deleted_user}

    return {"error": "User not found"}