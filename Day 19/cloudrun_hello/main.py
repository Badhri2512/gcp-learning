from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from Cloud Run training app"}

@app.get("/health")
def health():
    return {"status": "healthy"}
