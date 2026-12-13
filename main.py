from fastapi import FastAPI

# "app" is the variable Uvicorn looks for in: uvicorn main:app
app = FastAPI(title="Basic FastAPI App")


@app.get("/")
def read_root():
    """Return a welcome message."""
    return {"message": "Hello, FastAPI"}


# Path parameter: the value is part of the URL, e.g. /greet/Asha
@app.get("/greet/{name}")
def greet_by_path(name: str):
    """Greet the person named in the URL path."""
    return {"message": f"Hello, {name}!"}


# Query parameter: the value comes after "?", e.g. /greet?name=Asha
# If it is missing, the default "Guest" is used.
@app.get("/greet")
def greet_by_query(name: str = "Guest"):
    """Greet the person named in the query string."""
    return {"message": f"Hello, {name}!"}