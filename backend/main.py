from fastapi import FastAPI

app = FastAPI(title="HireSafe API")


@app.get("/health")
def health():
    return {"status": "ok"}