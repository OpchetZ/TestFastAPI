from fastapi import FastAPI

# สร้างตัวแอป
app = FastAPI()

items = []
@app.get("/")
def root():
    return {"message": "Hello World!"}

@app.post("/items")
def create_item(item: str):
    items.append(item)
    return items