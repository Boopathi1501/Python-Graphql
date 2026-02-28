# GraphQL with Ariadne – Beginner Guide (Python)

> A step-by-step tutorial that assumes you know nothing about GraphQL.
> Written like a patient teacher sitting right next to you.

---

## 1. What is GraphQL?

### The Simple Explanation

GraphQL is a **language** that lets your app **ask for data** from a server.

Think of it like this:

> You go to a restaurant. The waiter gives you a menu.
> You pick EXACTLY what you want.
> The waiter brings ONLY what you asked for. Nothing extra.

**GraphQL works the same way.**

Your app (the customer) asks the server (the kitchen) for SPECIFIC data.
The server sends back ONLY that data. Nothing more, nothing less.

### Why Does This Matter?

Before GraphQL, most apps used something called **REST API**.

Let's compare them with a simple example.

#### REST API (The Old Way)

Imagine you want to know a book's **title**. Just the title.

With REST, you ask the server:

```
GET /books/1
```

The server sends back EVERYTHING about the book:

```json
{
  "id": 1,
  "title": "Harry Potter",
  "author": "J.K. Rowling",
  "pages": 300,
  "publisher": "Bloomsbury",
  "isbn": "978-0747532699",
  "language": "English"
}
```

You only wanted the **title**, but you got 7 fields! That's like ordering a glass of water and getting the entire drinks menu delivered to your table.

#### GraphQL (The New Way)

With GraphQL, you ask the server:

```graphql
{
  book(id: 1) {
    title
  }
}
```

The server sends back:

```json
{
  "data": {
    "book": {
      "title": "Harry Potter"
    }
  }
}
```

You asked for the title. You got the title. That's it!

### The Restaurant Analogy (Full Picture)

| Restaurant        | GraphQL               |
|-------------------|-----------------------|
| The Menu          | The **Schema**        |
| Your Order        | The **Query**         |
| The Kitchen       | The **Server**        |
| The Waiter        | The **Resolver**      |
| Your Food         | The **Response/Data** |

Don't worry if these words are new. We will learn each one step by step.

---

## 2. What is Ariadne?

### The Simple Answer

**Ariadne** is a Python library (a tool) that helps you build a GraphQL server.

Think of it this way:

- **GraphQL** is the _language_ (the rules of how to ask for data).
- **Ariadne** is the _tool_ that helps you build the kitchen that understands that language.

### Why Ariadne?

There are many tools to build GraphQL servers. We use Ariadne because:

1. **It's written for Python** — since you already know Python, this is great!
2. **It's simple** — you write your schema (menu) in a plain text file, not in complicated Python code.
3. **It's beginner-friendly** — less code, easier to understand.
4. **It works with popular Python servers** — like ASGI apps (we'll learn about this later).

### How Ariadne Works (Big Picture)

Here's what happens when someone asks your GraphQL server for data:

```
1. Someone sends a QUERY (a question) → "Give me all books"
2. Ariadne reads your SCHEMA (menu)   → "Okay, 'books' is a valid thing to ask for"
3. Ariadne calls your RESOLVER (waiter)→ "Hey resolver, go get the books!"
4. The resolver gets the data          → Goes to the data and fetches books
5. Ariadne sends back the RESPONSE     → Sends the books back to the person
```

Don't worry if this feels confusing. It will all make sense once we start coding!

---

## 3. Project Overview

### What Are We Building?

We are going to build a **Simple Book API**.

An **API** is just a way for programs to talk to each other.
Our API will let people:

1. **View all books** — See a list of every book.
2. **View one book** — See details of a specific book (by its ID number).
3. **Add a new book** — Add a book to the list.

### What Will Our Book Data Look Like?

Each book will have:

- **id** — A unique number (like a roll number in school).
- **title** — The name of the book.
- **author** — Who wrote the book.
- **year** — The year the book was published (came out).

Example:

```
Book:
  id: 1
  title: "Harry Potter"
  author: "J.K. Rowling"
  year: 1997
```

### Two Important Concepts (Just Names for Now)

In GraphQL, there are two main actions:

- **Query** = READING data (looking at books). Like asking "What books do you have?"
- **Mutation** = CHANGING data (adding a book). Like saying "Add this new book."

We will build **both** in this tutorial.

---

## 4. Installing Required Tools

### Step 1: Check Your Python Version

Open your terminal (Command Prompt, PowerShell, or any terminal) and type:

```bash
python --version
```

You should see something like:

```
Python 3.10.x
```

**You need Python 3.7 or higher.** If your version starts with 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, or higher — you're good!

### Step 2: Create a Project Folder

If you haven't already, create a folder for this project:

```bash
mkdir GraphqlAriadne
cd GraphqlAriadne
```

### Step 3: Create a Virtual Environment (Optional but Recommended)

A **virtual environment** is like a clean, separate room for your project.

Why? Because different projects might need different tools. A virtual environment keeps this project's tools separate from other projects. It avoids messy conflicts.

Create one:

```bash
python -m venv venv
```

What does this mean?

- `python -m venv` → "Hey Python, use the venv module to create a virtual environment."
- `venv` → This is the NAME of the folder where the virtual environment will live.

Now, **activate** it (turn it on):

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**On Mac/Linux:**
```bash
source venv/bin/activate
```

You'll see `(venv)` appear at the beginning of your terminal line. That means it's working!

### Step 4: Install the Libraries

Now we install the tools we need:

```bash
pip install ariadne uvicorn
```

What did we just install?

| Package    | What It Does                                                        |
|------------|---------------------------------------------------------------------|
| `ariadne`  | The main tool. It helps us build our GraphQL server in Python.      |
| `uvicorn`  | A lightweight server that RUNS our app. Think of it as the engine that powers our kitchen. |

**Why `uvicorn`?**

Ariadne creates the app, but it needs something to actually START the app and listen for requests from users. That's what `uvicorn` does. It's like plugging in the kitchen appliances so they actually work.

To make sure everything installed correctly:

```bash
pip list
```

You should see `ariadne` and `uvicorn` in the list.

---

## 5. Project Folder Structure

By the end of this tutorial, your project will look like this:

```
GraphqlAriadne/
│
├── venv/                ← Virtual environment (auto-created, don't touch)
│
├── schema.graphql       ← The MENU — defines what data users can ask for
│
├── resolvers.py         ← The WAITER — connects the menu items to actual data
│
├── app.py               ← The KITCHEN DOOR — the main entry point of our server
│
└── GraphQL_Ariadne_Beginner_Guide.md   ← This tutorial file (you're reading it!)
```

### What Does Each File Do?

| File               | Role       | Restaurant Analogy                                    |
|--------------------|------------|-------------------------------------------------------|
| `schema.graphql`   | Schema     | The **menu card** — lists what you can order          |
| `resolvers.py`     | Resolvers  | The **waiter** — takes your order and gets your food  |
| `app.py`           | Server App | The **kitchen door** — where everything comes together|

Let's build each file now!

---

## 6. Creating the GraphQL Schema

### What is a Schema?

A **schema** is a **description** of your data. It's the menu of your API.

It answers the question: **"What can users ask for?"**

The schema says:
- Here are the types of data I have (books).
- Here is what you can read (queries).
- Here is what you can change (mutations).

### Create the Schema File

Create a new file called `schema.graphql` in your project folder.

Write this inside it:

```graphql
# This is our GraphQL schema file.
# It describes WHAT data exists and WHAT users can do.

# --- STEP 1: Define what a "Book" looks like ---

type Book {
    id: ID!
    title: String!
    author: String!
    year: Int!
}

# --- STEP 2: Define what users can READ (Queries) ---

type Query {
    books: [Book!]!
    book(id: ID!): Book
}

# --- STEP 3: Define what users can CHANGE (Mutations) ---

type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
}
```

### Explanation of EVERY Line

Let's go through this very carefully.

#### Part 1: The Book Type

```graphql
type Book {
    id: ID!
    title: String!
    author: String!
    year: Int!
}
```

- `type Book { }` → We are creating a new **type** called `Book`. A type is like a blueprint. It says "Every book will have these fields."

- `id: ID!` → Every book has an `id`. The type `ID` is a special type for unique identifiers. The `!` means **required** — every book MUST have an id. It cannot be empty.

- `title: String!` → Every book has a `title`. It's a `String` (text). The `!` means it's required.

- `author: String!` → Every book has an `author`. Also a required string.

- `year: Int!` → Every book has a `year`. `Int` means **integer** (a whole number like 1997, 2001). The `!` means it's required.

**In simple words:** We told GraphQL, "A Book has an id, a title, an author, and a year. All of them are mandatory."

#### Part 2: The Query Type

```graphql
type Query {
    books: [Book!]!
    book(id: ID!): Book
}
```

The `Query` type defines **what users can READ**. It's the "viewing" part of the menu.

- `books: [Book!]!` → Users can ask for `books`. It returns a **list** of books.
  - `[Book!]` → The square brackets `[ ]` mean "a list." `Book!` means each item in the list is a non-null Book.
  - The `!` outside the brackets means the list itself is required (it will always return a list, even if the list is empty `[]`).

- `book(id: ID!): Book` → Users can ask for ONE specific `book` by giving its `id`.
  - `(id: ID!)` → This is like a **parameter** in a Python function. The user must pass an `id`.
  - `: Book` → It returns a single `Book`. No `!` here — it might return `null` if no book is found with that id.

**In simple words:**
- `books` → "Give me ALL books."
- `book(id: ...)` → "Give me the book with THIS id."

#### Part 3: The Mutation Type

```graphql
type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
}
```

The `Mutation` type defines **what users can CHANGE**. It's the "action" part of the menu.

- `add_book(title: String!, author: String!, year: Int!): Book!`
  - `add_book` → The name of the action. "Add a book."
  - `(title: String!, author: String!, year: Int!)` → The user must provide a title, author, and year. All required.
  - `: Book!` → After adding, it returns the newly created `Book` back to the user. So they can see what was added.

**In simple words:** "To add a book, give me the title, author, and year. I'll add it and show you the new book."

### Summary of the Schema

| Item       | What It Does                          |
|------------|---------------------------------------|
| `Book`     | Describes what a book looks like      |
| `Query`    | Describes what data users can READ    |
| `Mutation` | Describes what data users can CHANGE  |

---

## 7. Writing Resolvers

### What is a Resolver?

A **resolver** is a **Python function** that actually GETS or CHANGES the data.

Remember our restaurant analogy?
- The **schema** is the menu (what you can order).
- The **resolver** is the waiter (who actually goes to the kitchen and gets your food).

When a user asks "give me all books," GraphQL looks at the schema, finds the `books` query, and then calls the **resolver function** for `books` to actually get the data.

### Create the Resolvers File

Create a new file called `resolvers.py` in your project folder.

Write this inside it:

```python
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

# Think of them as two waiters:
#   - One waiter handles "viewing" orders (query).
#   - Another waiter handles "action" orders (mutation).

# --- STEP 3: Create our fake database ---

# In a real app, you'd use a real database (like PostgreSQL or SQLite).
# For learning, we'll use a simple Python list.
# This list stores our books.

books_data = [
    {"id": "1", "title": "Harry Potter", "author": "J.K. Rowling", "year": 1997},
    {"id": "2", "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": "3", "title": "1984", "author": "George Orwell", "year": 1949},
]

# We start with 3 books already in our "database."
# Each book is a dictionary with id, title, author, and year.
# Notice: id is a STRING ("1"), not a number. GraphQL's ID type works with strings.

# --- STEP 4: A counter to help generate new IDs ---

next_id = 4

# When we add a new book, it needs a unique ID.
# The next book we add will get id "4", then "5", and so on.

# --- STEP 5: Resolver for "books" query (Get ALL books) ---

@query.field("books")
def resolve_books(_, info):
    """
    This function runs when someone asks for all books.
    It returns the entire list of books.
    """
    return books_data

# Let's break this down:
#
# @query.field("books")
#   This is a DECORATOR. It tells Ariadne:
#   "When someone asks for 'books' in a query, run THIS function."
#   The name "books" here matches the 'books' field in our schema's Query type.
#
# def resolve_books(_, info):
#   This is a regular Python function.
#
#   It takes 2 parameters (Ariadne always passes these):
#     _    → The "parent" value. For top-level queries, there's no parent,
#            so we use _ (underscore) to say "I don't need this."
#     info → Contains extra information about the query (we won't use it now,
#            but Ariadne requires it to be there).
#
# return books_data
#   We simply return our list of books. That's it!


# --- STEP 6: Resolver for "book" query (Get ONE book by ID) ---

@query.field("book")
def resolve_book(_, info, id):
    """
    This function runs when someone asks for a single book by its ID.
    It searches the list and returns the matching book.
    """
    # Loop through all books
    for book in books_data:
        # Check if this book's id matches the one the user asked for
        if book["id"] == id:
            return book  # Found it! Return this book.

    # If we went through the whole list and didn't find it:
    return None  # Return None (which becomes null in GraphQL)

# Let's break this down:
#
# @query.field("book")
#   When someone asks for 'book' (singular) in a query, run THIS function.
#
# def resolve_book(_, info, id):
#   Same as before, but now we have a third parameter: id.
#   Remember in our schema we wrote: book(id: ID!)
#   That 'id' argument gets passed to this function automatically!
#
# The for loop searches our list for a book with the matching id.
# If found, it returns that book.
# If not found, it returns None.


# --- STEP 7: Resolver for "add_book" mutation (Add a NEW book) ---

@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    """
    This function runs when someone wants to add a new book.
    It creates the book, adds it to the list, and returns the new book.
    """
    # We need to change the global next_id variable
    global next_id

    # Create a new book as a dictionary
    new_book = {
        "id": str(next_id),  # Convert the number to a string (IDs are strings)
        "title": title,       # Use the title the user provided
        "author": author,     # Use the author the user provided
        "year": year,         # Use the year the user provided
    }

    # Add the new book to our list (our fake database)
    books_data.append(new_book)

    # Increase the counter so the NEXT book gets a different ID
    next_id += 1

    # Return the new book so the user can see what was added
    return new_book

# Let's break this down:
#
# @mutation.field("add_book")
#   When someone uses the 'add_book' mutation, run THIS function.
#
# def resolve_add_book(_, info, title, author, year):
#   We get title, author, and year as parameters.
#   These match the arguments in our schema: add_book(title: String!, author: String!, year: Int!)
#
# global next_id
#   This lets us modify the next_id variable that lives outside this function.
#   In Python, if you want to change a variable from outside a function,
#   you need to say "global" first.
#
# We create a dictionary, add it to the list, increase the counter,
# and return the new book.
```

### How Do Resolvers Connect to the Schema?

Here's the magic connection:

```
Schema says:        books: [Book!]!
                        ↓ (name must match)
Resolver says:      @query.field("books")
                        ↓
Function runs:      def resolve_books(_, info): ...
```

```
Schema says:        book(id: ID!): Book
                        ↓
Resolver says:      @query.field("book")
                        ↓
Function runs:      def resolve_book(_, info, id): ...
```

```
Schema says:        add_book(title: String!, author: String!, year: Int!): Book!
                        ↓
Resolver says:      @mutation.field("add_book")
                        ↓
Function runs:      def resolve_add_book(_, info, title, author, year): ...
```

The **names must match exactly** between the schema and the resolver decorator. That's how Ariadne knows which function to call!

---

## 8. Creating the Server

### What is the Server File?

The server file is the **main entry point** of our app. It:

1. Loads the schema (the menu).
2. Connects the resolvers (the waiters).
3. Starts the server (opens the restaurant).

### Create the Server File

Create a new file called `app.py` in your project folder.

Write this inside it:

```python
# app.py
# This is the main file. It ties everything together and starts the server.

# --- STEP 1: Import the tools we need ---

from ariadne import make_executable_schema, load_schema_from_path
from ariadne.asgi import GraphQL

# Let's explain each import:
#
# load_schema_from_path
#   This function reads our schema.graphql file.
#   It loads the "menu" from the file so Ariadne can understand it.
#
# make_executable_schema
#   This function COMBINES our schema (menu) and resolvers (waiters)
#   into one working unit. It makes the schema "executable" —
#   meaning it can actually process requests.
#
# GraphQL (from ariadne.asgi)
#   This creates a server application that can receive and respond
#   to GraphQL requests. ASGI is a type of server standard in Python
#   (don't worry about the details — just know it's how Python web apps work).

# --- STEP 2: Import our resolvers ---

from resolvers import query, mutation

# Remember in resolvers.py we created:
#   query = QueryType()       ← holds all reading functions
#   mutation = MutationType() ← holds all changing functions
#
# We import them here so we can connect them to the schema.

# --- STEP 3: Load the schema from our file ---

type_defs = load_schema_from_path("schema.graphql")

# type_defs now contains the content of our schema.graphql file.
# "type_defs" stands for "type definitions" — it's the menu loaded into memory.

# --- STEP 4: Combine schema + resolvers into an executable schema ---

schema = make_executable_schema(type_defs, query, mutation)

# This is like hiring the waiters (query, mutation) and giving them the menu (type_defs).
# Now Ariadne knows:
#   - WHAT data exists (from type_defs)
#   - HOW to get/change the data (from query and mutation)

# --- STEP 5: Create the GraphQL app ---

app = GraphQL(schema, debug=True)

# GraphQL(schema, debug=True) creates a web application.
#
# schema → The combined schema + resolvers we just made.
#
# debug=True → If something goes wrong, show helpful error messages.
#              This is great for learning! In a real production app,
#              you would set this to False.
#
# 'app' is now a fully working GraphQL server, ready to receive requests!
```

### What is ASGI?

You might be wondering about the word **ASGI**.

**ASGI** stands for **Asynchronous Server Gateway Interface**. That sounds complicated, but here's the simple version:

> ASGI is a **standard** (a set of rules) for Python web servers. It tells Python apps how to talk to the internet.

Think of it like a **universal plug adapter**. ASGI makes sure our app can plug into web server tools like `uvicorn`.

You don't need to understand ASGI deeply right now. Just know that:
- Our app speaks ASGI.
- `uvicorn` understands ASGI.
- So they work together!

---

## 9. Running the Project

### Starting the Server

Make sure you're in your project folder (the folder that contains `app.py`).

Run this command:

```bash
uvicorn app:app --reload
```

Let's break down this command:

| Part        | Meaning                                                                 |
|-------------|-------------------------------------------------------------------------|
| `uvicorn`   | The server tool that runs our app.                                      |
| `app:app`   | `app` (before the colon) is the FILE name (`app.py`). `app` (after the colon) is the VARIABLE name inside that file (the `app = GraphQL(...)` we created). |
| `--reload`  | Auto-restart the server whenever you change a file. Very handy while developing! |

### What You Should See

After running the command, you should see something like:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx]
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

This means:

- Your server is RUNNING!
- It's available at `http://127.0.0.1:8000` (this is your own computer — also called `localhost`).
- Press `CTRL+C` to stop the server when you're done.

### What Just Happened?

When you ran that command:

1. `uvicorn` started up.
2. It loaded `app.py`.
3. `app.py` loaded the schema from `schema.graphql`.
4. `app.py` connected the resolvers from `resolvers.py`.
5. The server is now listening for GraphQL requests on port 8000.

Your restaurant is OPEN!

---

## 10. Testing GraphQL Queries

### The GraphQL Playground

Ariadne comes with a **built-in playground** — a web page where you can test your API right in the browser!

Open your web browser and go to:

```
http://127.0.0.1:8000
```

You'll see a nice interactive editor. This is called the **GraphQL Playground** (also known as GraphQL Explorer).

- The **left side** is where you TYPE your queries.
- The **right side** is where you SEE the results.

### Test 1: Get All Books (Query)

Type this on the left side of the playground:

```graphql
{
  books {
    id
    title
    author
    year
  }
}
```

Click the **Play button** (▶️) or press **Ctrl+Enter**.

**Expected Result (right side):**

```json
{
  "data": {
    "books": [
      {
        "id": "1",
        "title": "Harry Potter",
        "author": "J.K. Rowling",
        "year": 1997
      },
      {
        "id": "2",
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "year": 1937
      },
      {
        "id": "3",
        "title": "1984",
        "author": "George Orwell",
        "year": 1949
      }
    ]
  }
}
```

**What happened?**
- We asked for `books` (all books).
- For each book, we asked for `id`, `title`, `author`, and `year`.
- The server called our `resolve_books` function.
- It returned the full list.

### Test 2: Get Only Titles (Query — Ask for Less)

This is the POWER of GraphQL. You can ask for only what you need!

```graphql
{
  books {
    title
  }
}
```

**Expected Result:**

```json
{
  "data": {
    "books": [
      {
        "title": "Harry Potter"
      },
      {
        "title": "The Hobbit"
      },
      {
        "title": "1984"
      }
    ]
  }
}
```

See? We only asked for `title`, so we only got titles. No extra data!

### Test 3: Get One Book by ID (Query)

```graphql
{
  book(id: "1") {
    title
    author
  }
}
```

**Expected Result:**

```json
{
  "data": {
    "book": {
      "title": "Harry Potter",
      "author": "J.K. Rowling"
    }
  }
}
```

**What happened?**
- We asked for `book` with `id` of `"1"`.
- The server called our `resolve_book` function.
- It searched the list, found the book with id "1", and returned it.
- We only asked for `title` and `author`, so that's all we got.

### Test 4: Get a Book That Doesn't Exist (Query)

```graphql
{
  book(id: "999") {
    title
  }
}
```

**Expected Result:**

```json
{
  "data": {
    "book": null
  }
}
```

The book with id "999" doesn't exist, so it returns `null` (nothing). This is why we didn't put `!` after `Book` in `book(id: ID!): Book` in our schema — because it CAN be null.

### Test 5: Add a New Book (Mutation)

Now let's ADD a book! This uses a **mutation** because we're CHANGING data.

```graphql
mutation {
  add_book(title: "The Great Gatsby", author: "F. Scott Fitzgerald", year: 1925) {
    id
    title
    author
    year
  }
}
```

**Expected Result:**

```json
{
  "data": {
    "add_book": {
      "id": "4",
      "title": "The Great Gatsby",
      "author": "F. Scott Fitzgerald",
      "year": 1925
    }
  }
}
```

**What happened?**
- We used the `mutation` keyword (instead of `query`) because we're changing data.
- We called `add_book` with the title, author, and year.
- The server called our `resolve_add_book` function.
- It created a new book with id "4" and added it to the list.
- It returned the new book so we can see it was created.

### Test 6: Verify the Book Was Added (Query)

Now let's check that our new book is actually in the list:

```graphql
{
  books {
    id
    title
  }
}
```

**Expected Result:**

```json
{
  "data": {
    "books": [
      {
        "id": "1",
        "title": "Harry Potter"
      },
      {
        "id": "2",
        "title": "The Hobbit"
      },
      {
        "id": "3",
        "title": "1984"
      },
      {
        "id": "4",
        "title": "The Great Gatsby"
      }
    ]
  }
}
```

There it is! "The Great Gatsby" is now book number 4 in our list.

### Quick Syntax Reference

| What You Want To Do    | Syntax                                         |
|------------------------|-------------------------------------------------|
| Read data              | `{ books { title } }`                           |
| Read with argument     | `{ book(id: "1") { title } }`                   |
| Change data            | `mutation { add_book(title: "...", ...) { id } }`|

---

## 11. Common Beginner Mistakes

Here are mistakes that beginners often make, and how to fix them.

### Mistake 1: Running the server from the wrong folder

**Problem:**
```
ERROR: Error loading ASGI app. Could not import module "app".
```

**Why:** You're not in the folder that contains `app.py`.

**Fix:** Use `cd` to go into the correct folder:
```bash
cd GraphqlAriadne
```
Then run `uvicorn app:app --reload` again.

---

### Mistake 2: Schema field name doesn't match resolver name

**Problem:** Your query returns `null` even though you have data.

**Why:** The name in your schema and the name in your resolver don't match.

**Example of the bug:**

Schema says:
```graphql
type Query {
    allBooks: [Book!]!
}
```

Resolver says:
```python
@query.field("books")  # ← WRONG! Should be "allBooks"
def resolve_books(_, info):
    return books_data
```

**Fix:** Make sure the names match EXACTLY:
```python
@query.field("allBooks")  # ← Now it matches!
```

---

### Mistake 3: Forgetting `global` in the mutation resolver

**Problem:**
```
UnboundLocalError: local variable 'next_id' referenced before assignment
```

**Why:** You're trying to change `next_id` inside a function without saying `global next_id`.

**Fix:** Add `global next_id` at the top of your mutation function:
```python
def resolve_add_book(_, info, title, author, year):
    global next_id  # ← Don't forget this!
    ...
```

---

### Mistake 4: Using the wrong data type for ID

**Problem:** Querying by ID returns `null` even though the book exists.

**Why:** In GraphQL, `ID` is always a **string**. If you stored `id: 1` (a number) but the query sends `id: "1"` (a string), they won't match.

**Fix:** Always store IDs as strings in your data:
```python
{"id": "1", ...}  # ✅ Correct — string
{"id": 1, ...}    # ❌ Wrong — number
```

---

### Mistake 5: Forgetting to import resolvers in app.py

**Problem:**
```
Your queries return null or errors.
```

**Why:** You created resolvers but forgot to connect them to the schema.

**Fix:** Make sure `app.py` has:
```python
from resolvers import query, mutation  # ← Import both!

schema = make_executable_schema(type_defs, query, mutation)  # ← Pass both!
```

If you forget to pass `mutation`, then mutations won't work.
If you forget to pass `query`, then queries won't work.

---

### Mistake 6: Syntax errors in schema.graphql

**Problem:**
```
GraphQLSyntaxError: Syntax Error...
```

**Why:** There's a typo in your schema file. Common causes:
- Missing colon between field name and type
- Missing exclamation mark when it's needed
- Misspelled type names (e.g., `string` instead of `String`)

**Fix:** Double-check your schema file. GraphQL types start with a CAPITAL letter:
- `String` (not `string`)
- `Int` (not `int`)
- `ID` (not `id` or `Id`)
- `Boolean` (not `boolean` or `bool`)
- `Float` (not `float`)

---

### Mistake 7: Writing queries wrong in the Playground

**Problem:** The playground shows an error for your query.

**Common fixes:**

```graphql
# ❌ WRONG — Missing curly braces for fields
{
  books
}

# ✅ CORRECT — You must specify WHICH fields you want
{
  books {
    title
  }
}
```

```graphql
# ❌ WRONG — Forgot the "mutation" keyword
{
  add_book(title: "Test", author: "Me", year: 2024) {
    id
  }
}

# ✅ CORRECT — Mutations need the "mutation" keyword
mutation {
  add_book(title: "Test", author: "Me", year: 2024) {
    id
  }
}
```

---

## 12. Summary

### What You Learned

Congratulations! Here's everything you just learned:

| Concept            | What It Means                                      |
|--------------------|----------------------------------------------------|
| **GraphQL**        | A language for asking servers for SPECIFIC data     |
| **Schema**         | The menu — defines what data exists and what's possible |
| **Query**          | A request to READ data                             |
| **Mutation**       | A request to CHANGE data (add, update, delete)     |
| **Resolver**       | A Python function that actually gets/changes the data |
| **Ariadne**        | A Python library that makes building GraphQL servers easy |
| **Type**           | A blueprint for your data (like `Book`)            |
| **Playground**     | A browser tool to test your GraphQL API            |
| **ASGI**           | A standard that lets Python web apps talk to servers |
| **uvicorn**        | The server that runs your ASGI app                 |

### The Big Picture (One More Time)

```
User writes a Query          →  "Give me all books with their titles"
     ↓
Ariadne reads the Schema     →  "Yes, 'books' is a valid query, and 'title' is a valid field"
     ↓
Ariadne calls the Resolver   →  resolve_books() runs and returns the list
     ↓
Ariadne sends the Response   →  { "data": { "books": [{"title": "Harry Potter"}, ...] } }
```

### Files You Created

| File              | Purpose                                              |
|-------------------|------------------------------------------------------|
| `schema.graphql`  | Defines your data types, queries, and mutations      |
| `resolvers.py`    | Contains Python functions that handle each query/mutation |
| `app.py`          | Ties everything together and starts the server       |

### What to Learn Next

Now that you understand the basics, here are some things you can explore next:

1. **Subscriptions** — Real-time updates (like live notifications).
2. **Database integration** — Use a real database (like SQLite or PostgreSQL) instead of a Python list.
3. **Error handling** — Return friendly error messages when something goes wrong.
4. **Authentication** — Make sure only authorized users can access certain data.
5. **Pagination** — When you have thousands of books, return them in pages (like Google search results).
6. **Update and Delete mutations** — We only built "add." Try building "update a book" and "delete a book" on your own!

### A Small Challenge for You!

Try adding these features to your Book API on your own:

1. **Add a `delete_book` mutation** that removes a book by its ID.
2. **Add a `genre` field** to the Book type (like "Fantasy", "Science Fiction").
3. **Add a query** that filters books by author.

These exercises will help you practice what you just learned!

---

> **You did it!** You just built your first GraphQL API with Python and Ariadne.
> Keep experimenting, keep breaking things, and keep learning.
> Every expert was once a beginner. 🎉

---

*End of Tutorial*
