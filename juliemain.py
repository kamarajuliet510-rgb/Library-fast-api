from fastapi import FastAPI, Query
from pydantic import BaseModel
import asyncio

app = FastAPI()


class Book(BaseModel):
    title: str
    author: str
    genre: str


library = []


def find_book(book_id=None, title=None):
    for b in library:
        if (book_id is not None and b["id"] == book_id) or (title and b["title"].lower() == title.lower()):
            return b
    return None


@app.get("/")
async def index():
    return {
        "status": "running",
        "available": [b for b in library if b["available"]]
    }


@app.get("/books")
async def list_books(title: str = Query(None), author: str = Query(None), genre: str = Query(None)):
    await asyncio.sleep(0.2)
    data = library

    if title:
        data = [b for b in data if title.lower() in b["title"].lower()]

    if author:
        data = [b for b in data if author.lower() in b["author"].lower()]

    if genre:
        data = [b for b in data if genre.lower() in b["genre"].lower()]

    return {"total": len(data), "items": data}


@app.post("/books")
async def create_book(book: Book):
    await asyncio.sleep(0.2)

    record = {
        "id": len(library) + 1,
        "title": book.title,
        "author": book.author,
        "genre": book.genre,
        "available": True
    }

    library.append(record)

    return {"created": record}


@app.post("/borrow")
async def take_book(book_id: int = None, title: str = None):
    await asyncio.sleep(0.3)

    item = find_book(book_id, title)

    if not item:
        return {"error": "not found"}

    if not item["available"]:
        return {"error": "unavailable"}

    item["available"] = False

    return {"success": item}


@app.post("/return")
async def give_back(book_id: int = None, title: str = None):
    await asyncio.sleep(0.3)

    item = find_book(book_id, title)

    if not item:
        return {"error": "not found"}

    item["available"] = True

    return {"success": item}


@app.get("/available")
async def available_only():
    return {"items": [b for b in library if b["available"]]}


@app.get("/overdue")
async def overdue():
    return {"items": []}


@app.get("/search")
async def search(q: str):
    results = [b for b in library if q.lower() in b["title"].lower()]
    return {"results": results}

