# resolvers.py
# This file contains the "waiters" — the functions that actually get/change data.

# --- STEP 1: Import tools from Ariadne ---

from ariadne import QueryType, MutationType

# QueryType  → A tool that helps us create resolvers for READING data (queries).
# MutationType → A tool that helps us create resolvers for CHANGING data (mutations).

# --- STEP 2: Create resolver "containers" ---

query = QueryType()
mutation = MutationType()

# query    → This will hold all our "reading" functions.
# mutation → This will hold all our "changing" functions.

# --- STEP 3: Create our fake database ---

books_data = [
    {"id": "1" ,"published":True,"title": "Harry Potter", "author": "J.K. Rowling", "year": 1997},
    {"id": "2" ,"published":True,"title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": "3" ,"published":True,"title": "1984", "author": "George Orwell", "year": 1949},
]

# --- STEP 4: A counter to help generate new IDs ---

next_id = 4



# --- STEP 5: Resolver for "books" query (Get ALL books) ---

@query.field("books")
def resolve_books(_, info):
    """This function runs when someone asks for all books."""
    return books_data


# --- STEP 6: Resolver for "book" query (Get ONE book by ID) ---

@query.field("book")
def resolve_book(_, info, id):
    """This function runs when someone asks for a single book by its ID."""
    for book in books_data:
        if book["id"] == id:
            return book
    return None
@query.field("bookbyauthor")
def resolve_bookbyauthor(obj, info, **kwargs):
    author = kwargs.get("author")
    for book in books:
        if book["author"] == author:
            return book
    return None


# --- STEP 7: Resolver for "add_book" mutation (Add a NEW book) ---

@mutation.field("add_book")
def resolve_add_book(_, info,  title,published, author, year):
    """This function runs when someone wants to add a new book."""
    global next_id

    new_book = {
        "id": str(next_id),
        "name":str,
        "published":published,
        "title": title,
        "author": author,
        "year": year,
        

    }

    books_data.append(new_book)
    next_id += 1

 