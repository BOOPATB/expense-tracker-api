from fastapi import FastAPI

app =   FastAPI(
    title="My expense tracker API",
    description="This is a simple expense tracker API built with FastAPI.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Welcome to the expense tracker API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
