from fastapi import FastAPI

app = FastAPI()

x = 1


@app.get("/")
def read_root():
    global x
    x += 1
    return {"Hello": "World " + str(x)}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
