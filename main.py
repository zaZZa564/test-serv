from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

#БД в памяти
notes = [
    {"id": 1, "title": "first note", "content": "learn HTTP", "completed": False},
    {"id": 2, "title": "second note", "content": "learn GET and POST requests", "completed": False}
]

#Модель входных данных
class NoteCreate(BaseModel):
    title: str
    content: str
    completed: bool

@app.get("/")
def root():
    return {"message": "Server is running"}

@app.get("/notes")
def get_notes():
    return notes

@app.get("/notes/search")
def search_notes(query : str = Query(..., min_length=1)):
    query_lower = query.lower()
    matched_notes = [
        note for note in notes
        if query_lower in note["title"].lower()
    ]
    return matched_notes

@app.get("/notes/{note_id}")
def get_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@app.post("/notes", status_code=201)
def create_note(note: NoteCreate):
    new_id = max([n["id"] for n in notes], default=0) + 1
    new_note = {
        "id": new_id,
        "title": note.title,
        "content": note.content,
        "completed": note.completed
    }
    notes.append(new_note)
    return new_note

@app.delete("/notes/{note_id}")
def delete_note(note_id : int):
    for index, note in enumerate(notes):
        if note["id"] == note_id:
            deleted_note = notes.pop(index)
            return {
                "message": "Note deleted",
                "note": deleted_note
            }
    raise HTTPException(status_code=404, detail="Note not found")

@app.put("/notes/{note_id}")
def put_note(note_id : int, new_content : str):
    for note in notes:
        if note["id"] == note_id:
            note["content"] = new_content
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@app.patch("/notes/{note_id}/complete")
def note_complete(note_id : int):
    for note in notes:
        if note["id"] == note_id:
            note["completed"] = True
            return note
    raise HTTPException(status_code=404, detail="Note not found")

