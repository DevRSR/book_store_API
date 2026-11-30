from fastapi import FastAPI, HTTPException, Response


app = FastAPI()

books = [
    {
        "title": "Why we sleep: Unloacking the power of sleep and dream",
        "author": "Matthew Walker",
        "year": 2015
    },
    {
        "title": "Start with Why",
        "author": "Simon Sinek",
        "year": 2013
    },
    {
        "title": "Arc of the Possible",
        "author": "Waziri Adio",
        "year": 2022
    },
    {
        "title": "How China Escape poverty trap",
        "author": "Yeng Yeng Ang",
        "year": 2018
    },
    {
        "title": "Atomic Habit",
        "author": "James Clear",
        "year": 2016
    }
    
]

@app.get("/")

def read_root():
    return {
        "message": "Welcome to Gen AI book library",
        "status": "Ok"
    }

@app.get("/health")
def health_status(response: Response):
    response.status_code = 200
    return {
        "status_code":response.status_code,
        "is_ok": True
        }

@app.get("/books")
def get_books():

    return books

@app.get("/books/{book_title}")
def get_book(book_title:str):
     
     search_book = [book for book in books if book["title"].lower() == book_title.lower()]

     if search_book:
         return search_book
     else:
         raise HTTPException(status_code = 404, detail = "Book Not Found")
       