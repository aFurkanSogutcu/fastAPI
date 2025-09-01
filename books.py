from fastapi import FastAPI, Body

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

# ---GET---
@app.get("/books")
async def firstApi():
    return BOOKS

# ---Path---
# @app.get("/books/mybook")
# async def read_all_books():
#     return {'books_title': 'My favorite book'}

# @app.get("/books/{dynamic_param}") 
# async def read_all_books(dynamic_param: str):
#     return {'dynamic_param': dynamic_param}

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
# %20 means space between the words

# ---Query---
@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return
# /?category=science

@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and \
        book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

# ---POST---
@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)

# ---PUT---
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] == updated_book 

# ---DELETE---
@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break

# ---ASSIGNMENT---
# @app.get("/books/byauthor/")  bunun çalışması için bu fonksiyonu read_author_category_by_query fonksiyonunun üstüne taşımalıyız.
# bu yüzden fonksiyon sıraları fastapide önemli
@app.get("/books/byauthor/{author}")
async def get_authors_book(author: str):
    books_of_author = []
    for book in BOOKS:
        if book.get("author").casefold() == author.casefold():
            books_of_author.append(book)
    return books_of_author
