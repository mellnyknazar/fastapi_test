from fastapi import FastAPI
import uvicorn


app = FastAPI()




@app.get("/users", tags=["Users"], summary="Get Users")
async def get_users():
    return [{"id": 1, "name": "Artem"}]


if __name__ == "__main__":
    uvicorn.run("fastapi_in_docker:app", host="0.0.0.0")