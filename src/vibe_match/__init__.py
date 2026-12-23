from fastapi import FastAPI
import json

app = FastAPI()


@app.get("/")
@app.get("/health", include_in_schema=False)
async def root():
    return {"message": "Hello World"}

@app.get("/api/stickers")
def get_all_stickers():
    with open("cleaned_data.json", "r", encoding="utf-8") as f:
        file = json.load(f)
    return file

@app.get("/api/stickers/{id}")
async def get_sticker(id: str):
    with open("cleaned_data.json", "r", encoding="utf-8") as f:
        file = json.load(f)
    
    for sticker in file:
        if (sticker.get("id")==id):
            return sticker
    
    return {"error": "This sticker ID does not exist."}


@app.post("/api/suggestions")
async def post_suggestions():
    return {"message": "Hello World"}