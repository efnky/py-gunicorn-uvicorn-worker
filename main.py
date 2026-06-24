from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"msg": "py-gunicorn-uvicorn-worker"}
