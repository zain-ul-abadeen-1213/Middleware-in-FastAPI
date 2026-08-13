from fastapi import FastAPI, Request


app = FastAPI()

@app.middleware("http")
async def my_first_middleware(request: Request, call_next):
    print("Middleware: Before Handling the request")
    response = await call_next(request)
    print("Middleware: Before handling request but before returing response")
    return response

@app.get("/users")
async def get_users():
    print("Inside get_user endpoint")
    return{"msg": "All users"}