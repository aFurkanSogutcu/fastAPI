from typing import Optional
from fastapi import FastAPI, HTTPException, Path, Query, status
from pydantic import BaseModel, Field

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int 

    def __init__(self, id, title, author, description, rating, published_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

class BookRequest(BaseModel):
    id: Optional[int] = Field(description='ID is not needed on create', default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: int = Field(gt=1999, lt=2025)

    class Config:
        scheme_extra = {
            "example": {
                "title": "A new book",
                "author": "codingwithroby",
                "description": "A new description of a book",
                "rating": 5,
                "published_date": 2025
            }
        }

    # neden model_rating yazınca çalışmadı???
    # model_config = {
    #     "json_schema_extra": {
    #         "example": {
    #             "title": "A new book",
    #             "author": "codingwithroby",
    #             "description": "A new description of a book",
    #             "rating": 5,
    #             "published_date": 2013
    #         }
    #     }
    # }

BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5, 2011),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5, 2014),
    Book(3, 'Master Endpoints', 'codingwithroby', 'A awesome book!', 5, 2019),
    Book(4, 'HP1', 'Author 1', 'just book!', 2, 2011),
    Book(5, 'HP2', 'Author 2', 'good book!', 3, 2012),
    Book(6, 'HP3', 'Author 3', 'A very very excelent book!', 1, 2013)
]

@app.get("/books", status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

# using path parameter
@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Item Not Found")
        
# filter by rating (using query)
@app.get("/books/", status_code=status.HTTP_200_OK)
async def read_book_by_rating(book_raitng: int = Query(gt=0, lt=6)):
    books_to_return = []
    for book in BOOKS:
        if book.rating == book_raitng:
            books_to_return.append(book)
    return books_to_return

@app.get("/books/publish/", status_code=status.HTTP_200_OK)
async def filter_by_date(published_date: int =  Query(gt=1999, lt=2025)):
    books_by_date = []
    for i in range(len(BOOKS)):
        if BOOKS[i].published_date == published_date:
            books_by_date.append(BOOKS[i])
    return books_by_date

@app.post("/create-book", status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
    # print(type(book_request))
    new_book = Book(**book_request.model_dump())
    print(type(new_book))
    BOOKS.append(find_book_id(new_book))

def find_book_id(book: Book):
    book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1

    # if len(BOOKS) > 0:
    #     book.id = BOOKS[-1].id + 1
    # else:
    #     book.id = 1

    return book

@app.put("/books/update_book", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book: BookRequest):
    book_changed = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
            book_changed = True
    if not book_changed:
        raise HTTPException(status_code=404, detail="Item Not Found")

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    book_changed = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            break
    if not book_changed:
        raise HTTPException(status_code=404, detail="Item Not Found")



### STATUS CODES
"""
1xx -> Information Response: Request Processing
2xx -> Success: Request Successfully Complete
    200 -> OK / Successfull Request
    201 -> Created / POST
    204 -> No Content / Request was successful but did not create an entity
3xx -> Redirection: Further Action Must Be Complete
4xx -> Client Errors: An Error Was Caused By The Client
    400 -> Bad Request
    401 -> Unauthorized
    404 -> Not Found
    422 -> Unprocessable Entity
5xx -> Server Errors: An Error Occured On The Server    
    500 -> Internal Server Error
"""