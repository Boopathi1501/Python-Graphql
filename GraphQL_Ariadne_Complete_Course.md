# GraphQL with Python & Ariadne — Complete Beginner Course

> A step-by-step tutorial that assumes you know basic Python but nothing about GraphQL.
> Written like a patient teacher sitting right next to you.
> Every new word is explained. Every line of code is explained.

---

## Table of Contents

1. [What is GraphQL?](#chapter-1-what-is-graphql)
2. [Setup Python Project](#chapter-2-setup-python-project)
3. [Create First GraphQL Server](#chapter-3-create-first-graphql-server)
4. [Understand Schema Deeply](#chapter-4-understand-schema-deeply)
5. [Queries in Detail](#chapter-5-queries-in-detail)
6. [Mutations in Detail](#chapter-6-mutations-in-detail)
7. [Connect with SQLite Database](#chapter-7-connect-with-sqlite-database)
8. [Build Final Mini Project: Simple Todo App](#chapter-8-build-final-mini-project-simple-todo-app)
9. [Common Errors and Debugging](#chapter-9-common-errors-and-debugging)
10. [Final Summary + Interview Questions](#chapter-10-final-summary--interview-questions)

---

# Chapter 1: What is GraphQL?

## 1.1 The Simple Explanation

**GraphQL** is a **language** (a way of writing instructions) that lets your app **ask a server for data**.

Let me give you a simple analogy:

> Imagine you go to a restaurant.
> The waiter gives you a **menu**.
> You pick **EXACTLY** what you want.
> The waiter brings **ONLY** what you asked for. Nothing extra.

**GraphQL works the same way.**

- Your app (the customer) asks the server (the kitchen) for SPECIFIC data.
- The server sends back ONLY that data. Nothing more, nothing less.

### New words explained:

| Word       | Meaning |
|------------|---------|
| **Server** | A computer that stores data and sends it to other computers when asked. Think of it as "the kitchen" in a restaurant. |
| **API**    | A set of rules that lets two programs talk to each other. Like a waiter who takes your order and brings your food. |
| **Data**   | Information. Like the list of books, user details, etc. |

---

## 1.2 Why GraphQL? What Problem Does It Solve?

Before GraphQL, most apps used something called **REST API**.

Let's understand the problem with a story.

### The REST API Problem (The Old Way)

Imagine you want to know a user's **name**. Just the name. Nothing else.

With REST, you send a request (ask a question) to the server:

```
GET /users/1
```

The server sends back EVERYTHING about that user:

```json
{
  "id": 1,
  "name": "Boopathi",
  "email": "boopathi@example.com",
  "phone": "9876543210",
  "address": "Chennai, India",
  "age": 25,
  "role": "developer",
  "created_at": "2024-01-15"
}
```

You only wanted the **name**, but you got 8 fields! This is called **over-fetching** (getting more data than you need).

### The Opposite Problem: Under-fetching

Now imagine you want a user's name AND their recent orders. With REST, you might need TWO requests:

```
GET /users/1         → Gets user info
GET /users/1/orders  → Gets user's orders
```

Two trips to the server! This is called **under-fetching** (one request doesn't give you enough, so you need more requests).

### How GraphQL Fixes This

With GraphQL, you make ONE request and ask for EXACTLY what you need:

```graphql
{
  user(id: 1) {
    name
    orders {
      item
      price
    }
  }
}
```

The server sends back:

```json
{
  "data": {
    "user": {
      "name": "Boopathi",
      "orders": [
        { "item": "Laptop", "price": 50000 },
        { "item": "Mouse", "price": 500 }
      ]
    }
  }
}
```

ONE request. EXACT data. No more, no less.

---

## 1.3 REST vs GraphQL — Simple Comparison

| Feature              | REST API                        | GraphQL                          |
|----------------------|---------------------------------|----------------------------------|
| **Data you get**     | Server decides what to send     | YOU decide what to get           |
| **Number of requests** | Multiple URLs for different data | ONE single URL for everything   |
| **Over-fetching**    | Common (gets extra data)        | Never (you pick exactly)         |
| **Under-fetching**   | Common (need multiple calls)    | Never (one call gets all)        |
| **URL**              | Many URLs: `/users`, `/orders`  | One URL: `/graphql`              |
| **Learning curve**   | Easier to start                 | Slightly harder, but more powerful |

---

## 1.4 Basic Concepts (The 4 Building Blocks)

GraphQL has 4 main concepts. Let me explain each one:

### 1. Schema (The Menu)

The **Schema** is a **description** of ALL the data your server has and what users can do with it.

It's like the menu card at a restaurant. It lists:
- What items are available (data types)
- What you can order to view (queries)
- What you can order to change (mutations)

### 2. Query (The Order — for READING data)

A **Query** is a **request to READ data**. It's like saying "Show me the menu" or "I want to see the list of books."

Queries do NOT change anything. They only look at data.

```graphql
{
  books {
    title
  }
}
```

### 3. Mutation (The Order — for CHANGING data)

A **Mutation** is a **request to CHANGE data**. It's like saying "Add a new dish to the menu" or "Remove item #5."

Mutations can:
- **Create** new data (add a book)
- **Update** existing data (change a book's title)
- **Delete** data (remove a book)

```graphql
mutation {
  addBook(title: "New Book", author: "Someone") {
    id
    title
  }
}
```

### 4. Resolver (The Waiter)

A **Resolver** is a **function** (a piece of code) that actually DOES the work.

When someone sends a query, the resolver:
1. Receives the request
2. Gets the data (from a database, a list, an API, etc.)
3. Returns the data

Think of it as the waiter who takes your order, goes to the kitchen, and brings your food.

### The Full Picture — Restaurant Analogy

| Restaurant Concept | GraphQL Concept | Explanation |
|-------------------|-----------------|-------------|
| The Menu           | **Schema**      | Lists what's available and what you can do |
| Your Order (viewing) | **Query**    | "Show me the pasta options" |
| Your Order (action)  | **Mutation** | "Add extra cheese to my pizza" |
| The Waiter         | **Resolver**    | Takes your order and brings the food |
| Your Food          | **Response**    | The data you get back |

---

## 1.5 Practice Tasks for Chapter 1

Answer these in your own words:

1. What is over-fetching? Give your own example.
2. What is under-fetching? Give your own example.
3. What is the difference between a Query and a Mutation?
4. In the restaurant analogy, what does the Schema represent?
5. Why do we need only ONE URL in GraphQL but MANY URLs in REST?

---

## 1.6 Check Your Understanding

Try to answer before looking at the answers:

**Q1: If I want to READ a list of students, do I use a Query or a Mutation?**
> Answer: Query. Because you're only READING (looking at) data, not changing it.

**Q2: If I want to DELETE a student, do I use a Query or a Mutation?**
> Answer: Mutation. Because you're CHANGING data (removing it).

**Q3: What sends data back when a query is received?**
> Answer: The Resolver. It's the function that actually gets and returns the data.

---

# Chapter 2: Setup Python Project

## 2.1 What You Need Before Starting

Before we write any code, make sure you have:

1. **Python 3.7 or higher** installed on your computer
2. **A code editor** (VS Code is recommended, but any editor works)
3. **A terminal** (Command Prompt, PowerShell, or Git Bash on Windows)

### Check Your Python Version

Open your terminal and type:

```bash
python --version
```

You should see something like:

```
Python 3.10.x
```

If it says Python 3.7 or higher (3.8, 3.9, 3.10, 3.11, 3.12, 3.13...) — you're good!

If you get an error "python is not recognized," try:

```bash
python3 --version
```

If that also doesn't work, you need to install Python from https://www.python.org/downloads/

---

## 2.2 Create Your Project Folder

Let's create a folder for our project:

```bash
mkdir GraphqlAriadne
cd GraphqlAriadne
```

**Line by line:**
- `mkdir GraphqlAriadne` → "Make a directory (folder) called GraphqlAriadne"
- `cd GraphqlAriadne` → "Change directory (go inside) the folder we just created"

---

## 2.3 Create a Virtual Environment

### What is a Virtual Environment?

A **virtual environment** is like a **separate, clean room** for your project.

Why do we need it? Because:
- Different projects need different tools (libraries)
- If Project A needs library version 1.0 and Project B needs version 2.0, they would conflict
- A virtual environment keeps each project's tools **separate**

### Create the Virtual Environment

```bash
python -m venv venv
```

**What this means:**
- `python` → Use Python
- `-m venv` → Run the module called `venv` (a built-in tool for creating virtual environments)
- `venv` → The NAME of the folder where the virtual environment will be stored

After running this, you'll see a new folder called `venv` in your project.

### Activate the Virtual Environment

**On Windows (Command Prompt):**
```bash
venv\Scripts\activate
```

**On Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**On Windows (Git Bash):**
```bash
source venv/Scripts/activate
```

**On Mac/Linux:**
```bash
source venv/bin/activate
```

After activating, you'll see `(venv)` at the beginning of your terminal line:

```
(venv) C:\Boopathi\GraphqlAriadne>
```

This means the virtual environment is **active**. Any libraries you install now will go ONLY into this project.

### How to Deactivate (Turn Off) Later

When you're done working, you can turn off the virtual environment:

```bash
deactivate
```

---

## 2.4 Install Required Libraries

Now let's install the tools we need:

```bash
pip install ariadne uvicorn
```

**What is `pip`?**
`pip` is Python's **package manager**. It downloads and installs libraries (tools) from the internet.

**What did we install?**

| Library    | What It Does |
|------------|--------------|
| `ariadne`  | A Python library that helps us build a GraphQL server. It handles schemas, queries, mutations, and resolvers. |
| `uvicorn`  | A lightweight web server that RUNS our app. It listens for requests and forwards them to our app. Think of it as the engine that powers our restaurant. |

### Verify Installation

```bash
pip list
```

This shows all installed libraries. You should see `ariadne` and `uvicorn` in the list.

You can also check their versions specifically:

```bash
pip show ariadne
pip show uvicorn
```

---

## 2.5 Project Folder Structure

After setup, your project should look like this:

```
GraphqlAriadne/
│
├── venv/                    ← Virtual environment folder (auto-created, don't edit)
│   ├── Scripts/ (or bin/)   ← Contains the activate script
│   └── Lib/                 ← Contains installed libraries
│
└── (empty — we'll add files next)
```

By the end of the course, it will look like this:

```
GraphqlAriadne/
│
├── venv/                    ← Virtual environment (don't touch)
│
├── schema.graphql           ← The SCHEMA (menu) — defines data types, queries, mutations
│
├── resolvers.py             ← The RESOLVERS (waiters) — functions that handle requests
│
├── app.py                   ← The MAIN APP (kitchen door) — ties everything together
│
├── todo_schema.graphql      ← Schema for the Todo App project (Chapter 8)
│
├── todo_resolvers.py        ← Resolvers for the Todo App project (Chapter 8)
│
├── todo_app.py              ← Main app for the Todo App project (Chapter 8)
│
├── database.py              ← SQLite database setup (Chapter 7)
│
└── todo.db                  ← SQLite database file (auto-created)
```

---

## 2.6 Practice Tasks for Chapter 2

1. Create the project folder and virtual environment on your computer.
2. Activate the virtual environment and confirm you see `(venv)` in your terminal.
3. Install `ariadne` and `uvicorn`.
4. Run `pip list` and check that both libraries appear.
5. Try `deactivate` to turn off the virtual environment, then activate it again.

---

# Chapter 3: Create First GraphQL Server

Let's build our first GraphQL server step by step. We'll create a simple "Hello World" first, then build a Book API.

## 3.1 The Simplest GraphQL Server — Hello World

Before building something complex, let's start with the simplest possible example.

### Step 1: Create the Schema File

Create a new file called `schema.graphql` in your project folder.

```graphql
type Query {
    hello: String!
}
```

**Line by line:**

- `type Query { }` → This defines what users can READ. The `Query` type is special in GraphQL — it's the entry point for all reading operations.
- `hello: String!` → There is one thing users can ask for: `hello`. It returns a `String` (text). The `!` means it will ALWAYS return a value (never null/empty).

**In simple words:** "Users can ask for 'hello' and they'll get a text response."

### Step 2: Create the Resolvers File

Create a new file called `resolvers.py`:

```python
# resolvers.py — The functions that handle requests

# Step 1: Import QueryType from ariadne
from ariadne import QueryType

# QueryType is a class (a blueprint) from the ariadne library.
# It helps us create functions that handle "reading" requests.

# Step 2: Create a query resolver container
query = QueryType()

# This creates an object called "query".
# We will attach our resolver functions to this object.

# Step 3: Create the resolver for "hello"
@query.field("hello")
def resolve_hello(_, info):
    return "Hello! Welcome to GraphQL with Ariadne!"

# Let's break this down:
#
# @query.field("hello")
#   This is called a DECORATOR in Python.
#   A decorator is a special tag you put above a function to add extra behavior.
#   This one says: "When someone asks for 'hello' in a query, run THIS function."
#   The name "hello" must EXACTLY match the field name in schema.graphql.
#
# def resolve_hello(_, info):
#   This is the function that runs.
#   It MUST accept two parameters (Ariadne always passes them):
#
#   _ (underscore)
#     This is the "parent" value. For top-level queries, there is no parent,
#     so we use _ to say "I don't need this value."
#     The _ is a Python convention meaning "unused variable."
#
#   info
#     This contains information about the query itself (like which fields
#     were requested). We won't use it now, but it MUST be there.
#
# return "Hello! Welcome to GraphQL with Ariadne!"
#   The function returns a string. This string gets sent back to the user.
```

### Step 3: Create the App File

Create a new file called `app.py`:

```python
# app.py — The main entry point that ties everything together

# Step 1: Import tools from ariadne
from ariadne import make_executable_schema, load_schema_from_path
from ariadne.asgi import GraphQL

# load_schema_from_path → Reads our schema.graphql file and loads it into memory.
#
# make_executable_schema → Combines the schema (menu) and resolvers (waiters)
#   into one working unit. "Executable" means "ready to actually process requests."
#
# GraphQL (from ariadne.asgi) → Creates a web application that can receive
#   GraphQL requests from users.

# Step 2: Import our resolvers
from resolvers import query

# We import the "query" object from resolvers.py.
# This object contains all our reading functions.

# Step 3: Load the schema
type_defs = load_schema_from_path("schema.graphql")

# type_defs now holds the content of our schema file.
# "type_defs" means "type definitions" — the rules about what data exists.

# Step 4: Combine schema + resolvers
schema = make_executable_schema(type_defs, query)

# This creates a "working schema" by combining:
#   - type_defs (the menu — what can be ordered)
#   - query (the waiters — who handles the orders)

# Step 5: Create the app
app = GraphQL(schema, debug=True)

# GraphQL(schema, debug=True) creates a web application.
#   schema → The combined schema + resolvers.
#   debug=True → Show detailed error messages (helpful while learning).
#
# "app" is now a fully working GraphQL server!
```

### Step 4: Run the Server

In your terminal (make sure the virtual environment is active):

```bash
uvicorn app:app --reload
```

**What this command means:**

| Part       | Meaning |
|------------|---------|
| `uvicorn`  | The server tool |
| `app`      | The file name (app.py — without the .py) |
| `:app`     | The variable name inside that file (`app = GraphQL(...)`) |
| `--reload` | Auto-restart when you change any file |

You should see:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Application startup complete.
```

### Step 5: Test in Your Browser

Open your browser and go to: **http://127.0.0.1:8000**

You'll see the **GraphQL Playground** — an interactive editor where you type queries on the left and see results on the right.

Type this on the left side:

```graphql
{
  hello
}
```

Click the **Play button** (triangle icon) or press **Ctrl+Enter**.

**Result (right side):**

```json
{
  "data": {
    "hello": "Hello! Welcome to GraphQL with Ariadne!"
  }
}
```

**Congratulations! You just ran your first GraphQL query!**

Notice the response structure:
- Everything is wrapped in a `"data"` object
- Inside `"data"`, the key `"hello"` matches our query field name
- The value is what our resolver function returned

---

## 3.2 Build the Book API Server

Now let's build something more useful — a Book API with multiple queries and a mutation.

### Step 1: Update schema.graphql

Replace the content of `schema.graphql` with:

```graphql
# schema.graphql — The menu for our Book API

# Define what a "Book" looks like
type Book {
    id: ID!
    title: String!
    author: String!
    year: Int!
}

# Define what users can READ
type Query {
    books: [Book!]!
    book(id: ID!): Book
}

# Define what users can CHANGE
type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
}
```

**Every line explained:**

**The Book type:**
```
type Book {       → "I'm defining a new data type called Book"
    id: ID!       → "Every book has an id. ID is a special type for unique identifiers. ! means required."
    title: String! → "Every book has a title. It's text (String). Required."
    author: String! → "Every book has an author. Text. Required."
    year: Int!     → "Every book has a year. Int means integer (whole number like 1997). Required."
}
```

**The Query type:**
```
type Query {
    books: [Book!]!       → "Users can ask for ALL books. Returns a list of Book objects."
    book(id: ID!): Book   → "Users can ask for ONE book by its id."
}
```

Let me explain `[Book!]!` carefully:
- `Book` → A single book
- `Book!` → A single book that is NOT null (always has a value)
- `[Book!]` → A list of non-null books
- `[Book!]!` → A list of non-null books, and the list itself is also not null (you always get a list, even if it's empty `[]`)

And `book(id: ID!): Book` (no `!` after `Book`):
- This means the result CAN be null — if no book with that ID exists, it returns null

**The Mutation type:**
```
type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
}
```
- `add_book` → Name of the action
- `(title: String!, author: String!, year: Int!)` → Required inputs
- `: Book!` → Returns the newly created book

### Step 2: Update resolvers.py

Replace the content of `resolvers.py` with:

```python
# resolvers.py — Functions that handle queries and mutations for the Book API

from ariadne import QueryType, MutationType

# QueryType → For creating "reading" resolver functions
# MutationType → For creating "changing" resolver functions

# Create resolver containers
query = QueryType()       # Handles all Query resolvers
mutation = MutationType() # Handles all Mutation resolvers

# Our "database" — a simple Python list
# In a real app, this would be a real database (PostgreSQL, SQLite, etc.)
# For learning, a list works perfectly.
books_data = [
    {"id": "1", "title": "Harry Potter", "author": "J.K. Rowling", "year": 1997},
    {"id": "2", "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": "3", "title": "1984", "author": "George Orwell", "year": 1949},
]

# A counter for generating unique IDs
next_id = 4  # The next book added will get id "4"


# --- QUERY RESOLVERS (for reading data) ---

@query.field("books")
def resolve_books(_, info):
    """Return ALL books."""
    return books_data

# @query.field("books") → When someone queries "books", run this function.
# The function simply returns the entire list. That's it!


@query.field("book")
def resolve_book(_, info, id):
    """Return ONE book by its ID."""
    for book in books_data:       # Loop through all books
        if book["id"] == id:      # Check if this book's id matches
            return book           # Found it! Return it.
    return None                   # Not found — return None (null in GraphQL)

# @query.field("book") → When someone queries "book", run this function.
# The third parameter "id" matches the argument in the schema: book(id: ID!)
# Ariadne automatically passes the id argument to this function.


# --- MUTATION RESOLVERS (for changing data) ---

@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    """Add a new book to the list."""
    global next_id  # We need to modify the variable outside this function

    # Create the new book
    new_book = {
        "id": str(next_id),  # Convert number to string (GraphQL ID is a string)
        "title": title,
        "author": author,
        "year": year,
    }

    books_data.append(new_book)  # Add to our list
    next_id += 1                  # Increment counter for next book

    return new_book  # Return the newly created book

# @mutation.field("add_book") → When someone uses "add_book" mutation, run this.
# Parameters title, author, year match the schema arguments.
# "global next_id" — In Python, to modify a variable defined outside a function,
#   you must declare it as "global" inside the function.
```

### Step 3: Update app.py

Replace the content of `app.py` with:

```python
# app.py — Main entry point for the Book API

from ariadne import make_executable_schema, load_schema_from_path
from ariadne.asgi import GraphQL
from resolvers import query, mutation  # Import BOTH query and mutation

# Load the schema file
type_defs = load_schema_from_path("schema.graphql")

# Combine schema + all resolvers
schema = make_executable_schema(type_defs, query, mutation)

# Create the app
app = GraphQL(schema, debug=True)
```

### Step 4: Run and Test

If the server is still running, it will auto-reload (because of `--reload`). If not:

```bash
uvicorn app:app --reload
```

Go to **http://127.0.0.1:8000** and try these queries:

**Test 1: Get all books**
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

**Test 2: Get only titles**
```graphql
{
  books {
    title
  }
}
```

**Test 3: Get one book by ID**
```graphql
{
  book(id: "2") {
    title
    author
  }
}
```

**Test 4: Add a new book**
```graphql
mutation {
  add_book(title: "The Great Gatsby", author: "F. Scott Fitzgerald", year: 1925) {
    id
    title
  }
}
```

**Test 5: Verify the book was added**
```graphql
{
  books {
    id
    title
  }
}
```

---

## 3.3 Practice Tasks for Chapter 3

1. Run the Hello World example and see the response.
2. Run the Book API and try all 5 tests above.
3. Add 2 more books using the mutation.
4. Try asking for a book with an ID that doesn't exist. What do you get?
5. Try asking for only `id` and `year` of all books (not title or author).

---

# Chapter 4: Understand Schema Deeply

Now that you've built a working server, let's understand the schema in much more detail.

## 4.1 What is a Type?

A **Type** in GraphQL is a **blueprint** that describes the shape of your data. It tells GraphQL:
- What fields (properties) an object has
- What kind of data each field holds

Think of it like a **form template**:

```
Student Registration Form:
  Name: _____________ (text)
  Age: ______________ (number)
  Email: ____________ (text)
```

In GraphQL, this becomes:

```graphql
type Student {
    name: String!
    age: Int!
    email: String!
}
```

---

## 4.2 Scalar Types (Basic Data Types)

GraphQL has 5 **scalar types** (basic, simple data types):

| Scalar Type | What It Is | Python Equivalent | Example |
|-------------|------------|-------------------|---------|
| `String`    | Text       | `str`             | `"Hello"`, `"Boopathi"` |
| `Int`       | Whole number | `int`           | `1`, `42`, `-5` |
| `Float`     | Decimal number | `float`       | `3.14`, `99.99` |
| `Boolean`   | True or False | `bool`         | `true`, `false` |
| `ID`        | Unique identifier | `str`      | `"1"`, `"abc123"` |

### Important Notes:

- **String** starts with a capital `S` (not `string`)
- **Int** starts with a capital `I` (not `int`)
- **Boolean** starts with a capital `B` (not `boolean` or `bool`)
- **ID** is all caps. It's always treated as a string internally, but it signals "this is a unique identifier"
- **Float** starts with a capital `F` (not `float`)

### Example:

```graphql
type Product {
    id: ID!
    name: String!
    price: Float!
    quantity: Int!
    in_stock: Boolean!
}
```

This says:
- A Product has an `id` (unique identifier)
- A `name` (text)
- A `price` (decimal number like 19.99)
- A `quantity` (whole number like 50)
- An `in_stock` flag (true or false)

---

## 4.3 Fields

**Fields** are the individual properties inside a type. They are like columns in a table.

```graphql
type Book {
    id: ID!        ← This is a FIELD
    title: String! ← This is a FIELD
    author: String! ← This is a FIELD
    year: Int!      ← This is a FIELD
}
```

Each field has:
1. **A name** → `title`, `author`, etc.
2. **A type** → `String`, `Int`, etc.
3. **Optionally a `!`** → Means "required" (non-null)

---

## 4.4 Non-Null (`!`)

The exclamation mark `!` means **"this field will NEVER be null."**

**What is null?** Null means "nothing" or "empty" or "no value."

| Declaration      | Meaning |
|------------------|---------|
| `title: String!` | Title will ALWAYS have a value. Never null. |
| `title: String`  | Title MIGHT be null. It could be empty. |

### When to use `!`:

- Use `!` when a field should ALWAYS have a value (like a name or id)
- Don't use `!` when a field might sometimes be empty (like a phone number — not everyone has one)

### Example:

```graphql
type User {
    id: ID!              # Always has an ID — required
    name: String!        # Always has a name — required
    email: String!       # Always has an email — required
    phone: String        # Might not have a phone — optional (no !)
    nickname: String     # Might not have a nickname — optional
}
```

---

## 4.5 List Types (`[ ]`)

Square brackets `[ ]` mean **"a list of"** (like a Python list).

| Declaration      | Meaning |
|------------------|---------|
| `[String]`       | A list of strings (some could be null) |
| `[String!]`      | A list of strings (none can be null) |
| `[String!]!`     | A required list of non-null strings |
| `[String]!`      | A required list (but items inside can be null) |

### Let me explain each combination:

```
[String]     → Can return: ["hi", null, "bye"]  or  null
                The list itself can be null.
                Items in the list can be null.

[String!]    → Can return: ["hi", "bye"]  or  null
                The list itself can be null.
                But items in the list CANNOT be null.

[String!]!   → Can return: ["hi", "bye"]  or  []
                The list itself CANNOT be null (but can be empty []).
                Items in the list CANNOT be null.

[String]!    → Can return: ["hi", null, "bye"]  or  []
                The list itself CANNOT be null.
                But items in the list CAN be null.
```

### Most common usage:

`[Book!]!` — "Always return a list. Every item in the list is a valid Book."

This is the most common and safest pattern. You'll see it a lot.

---

## 4.6 Arguments

**Arguments** are like **parameters in a Python function**. They let users pass values to a query or mutation.

```graphql
type Query {
    book(id: ID!): Book
}
```

Here, `(id: ID!)` is the argument. The user MUST provide an `id` to get a book.

### Multiple Arguments:

```graphql
type Query {
    books(author: String, year: Int): [Book!]!
}
```

This query accepts TWO optional arguments:
- `author` — filter by author (optional, no `!`)
- `year` — filter by year (optional, no `!`)

### Arguments in the Resolver:

Each argument becomes a parameter in your Python function:

```python
@query.field("books")
def resolve_books(_, info, author=None, year=None):
    result = books_data

    if author:
        result = [b for b in result if b["author"] == author]

    if year:
        result = [b for b in result if b["year"] == year]

    return result
```

Notice: optional arguments should have default values (`=None`) in Python.

---

## 4.7 Custom Object Types and Nesting

You can create types that **reference other types**. This is called **nesting**.

```graphql
type Author {
    id: ID!
    name: String!
    country: String!
}

type Book {
    id: ID!
    title: String!
    year: Int!
    author: Author!      # ← This field is another type, not a scalar!
}

type Query {
    books: [Book!]!
}
```

Now a `Book` has an `author` field that is an `Author` object (not just a string).

Users can query nested data:

```graphql
{
  books {
    title
    author {
      name
      country
    }
  }
}
```

This would return:

```json
{
  "data": {
    "books": [
      {
        "title": "Harry Potter",
        "author": {
          "name": "J.K. Rowling",
          "country": "England"
        }
      }
    ]
  }
}
```

We'll practice this in the next chapter.

---

## 4.8 The Special Types: Query and Mutation

GraphQL has two **special** types that every schema needs:

| Type       | Purpose | Required? |
|------------|---------|-----------|
| `Query`    | Defines all reading operations | YES (every schema must have this) |
| `Mutation` | Defines all changing operations | NO (optional, but most apps need it) |

You can also have a `Subscription` type for real-time data, but we won't cover that in this course.

---

## 4.9 Complete Schema Example

Here's a more complex schema to show everything together:

```graphql
# A complete example showing all schema concepts

type Author {
    id: ID!
    name: String!
    country: String
    books: [Book!]!
}

type Book {
    id: ID!
    title: String!
    author: Author!
    year: Int!
    price: Float
    available: Boolean!
    tags: [String!]
}

type Query {
    # Get all books
    books: [Book!]!

    # Get one book by ID
    book(id: ID!): Book

    # Search books by title (partial match)
    searchBooks(keyword: String!): [Book!]!

    # Get all authors
    authors: [Author!]!
}

type Mutation {
    # Add a new book
    addBook(title: String!, authorId: ID!, year: Int!, price: Float): Book!

    # Delete a book
    deleteBook(id: ID!): Boolean!
}
```

---

## 4.10 Practice Tasks for Chapter 4

1. Create a `type Student` with fields: id, name, grade (Int), email, phone (optional).
2. What does `[Int!]!` mean? Write it in plain English.
3. What's the difference between `name: String` and `name: String!`?
4. Write a `type Query` that has:
   - A query to get all students
   - A query to get one student by id
   - A query to search students by name
5. Write a `type Mutation` that has:
   - Add a new student
   - Delete a student by id

---

## 4.11 Check Your Understanding

**Q1: What are the 5 scalar types in GraphQL?**
> Answer: String, Int, Float, Boolean, ID

**Q2: What does `!` mean after a type?**
> Answer: The field is non-null (required). It will always have a value.

**Q3: What does `[Book!]!` mean?**
> Answer: A required list of non-null Book objects. The list is always returned (never null), and every item in the list is a valid Book.

**Q4: Can a Query type field have arguments?**
> Answer: Yes! Like `book(id: ID!): Book` — the `id` is an argument.

---

# Chapter 5: Queries in Detail

Queries are the READ operations. Let's explore them deeply.

## 5.1 Simple Query

A simple query asks for data without any conditions.

**Schema:**
```graphql
type Query {
    books: [Book!]!
    message: String!
}
```

**Resolver:**
```python
@query.field("books")
def resolve_books(_, info):
    return books_data

@query.field("message")
def resolve_message(_, info):
    return "Welcome to our Book Store API!"
```

**Query in Playground:**
```graphql
{
  message
  books {
    title
  }
}
```

**Result:**
```json
{
  "data": {
    "message": "Welcome to our Book Store API!",
    "books": [
      { "title": "Harry Potter" },
      { "title": "The Hobbit" },
      { "title": "1984" }
    ]
  }
}
```

Notice: You can ask for MULTIPLE things in one query! We asked for `message` AND `books` at the same time.

---

## 5.2 Query with Arguments

Arguments let users pass values to filter or find specific data.

**Schema:**
```graphql
type Query {
    book(id: ID!): Book
    booksByYear(year: Int!): [Book!]!
    booksByAuthor(author: String!): [Book!]!
}
```

**Resolver:**
```python
@query.field("book")
def resolve_book(_, info, id):
    for book in books_data:
        if book["id"] == id:
            return book
    return None

@query.field("booksByYear")
def resolve_books_by_year(_, info, year):
    # List comprehension: filter books where the year matches
    return [book for book in books_data if book["year"] == year]

# Explanation of list comprehension:
# [book for book in books_data if book["year"] == year]
# This is the same as:
#   result = []
#   for book in books_data:
#       if book["year"] == year:
#           result.append(book)
#   return result
# But shorter!

@query.field("booksByAuthor")
def resolve_books_by_author(_, info, author):
    return [book for book in books_data if book["author"].lower() == author.lower()]

# .lower() converts text to lowercase so "j.k. rowling" matches "J.K. Rowling"
```

**Query in Playground:**
```graphql
{
  book(id: "1") {
    title
    author
  }
}
```

```graphql
{
  booksByYear(year: 1997) {
    title
    author
  }
}
```

```graphql
{
  booksByAuthor(author: "George Orwell") {
    title
    year
  }
}
```

---

## 5.3 Query with Optional Arguments

Sometimes you want arguments to be optional (the user doesn't have to provide them).

**Schema:**
```graphql
type Query {
    books(author: String, year: Int, limit: Int): [Book!]!
}
```

Notice: No `!` after `String`, `Int`, `Int` — they are all optional.

**Resolver:**
```python
@query.field("books")
def resolve_books(_, info, author=None, year=None, limit=None):
    # Start with all books
    result = books_data

    # Filter by author if provided
    if author is not None:
        result = [b for b in result if b["author"].lower() == author.lower()]

    # Filter by year if provided
    if year is not None:
        result = [b for b in result if b["year"] == year]

    # Limit the number of results if provided
    if limit is not None:
        result = result[:limit]  # Python slicing: take first 'limit' items

    return result
```

**Queries:**
```graphql
# Get all books (no filters)
{
  books {
    title
  }
}

# Get books by a specific author
{
  books(author: "J.K. Rowling") {
    title
    year
  }
}

# Get only 2 books
{
  books(limit: 2) {
    title
  }
}

# Combine filters
{
  books(year: 1997, limit: 1) {
    title
    author
  }
}
```

---

## 5.4 Nested Query

Nested queries let you ask for related data in one request. This is one of GraphQL's most powerful features.

Let's build an example with Authors and Books where a Book has an Author object.

**Schema:**
```graphql
type Author {
    id: ID!
    name: String!
    country: String!
}

type Book {
    id: ID!
    title: String!
    year: Int!
    author: Author!
}

type Query {
    books: [Book!]!
    book(id: ID!): Book
}
```

**Resolver:**
```python
from ariadne import QueryType, ObjectType

query = QueryType()

# ObjectType lets us create resolvers for fields inside a custom type
book_type = ObjectType("Book")

# Our data — books store an author_id, not the full author
authors_data = [
    {"id": "1", "name": "J.K. Rowling", "country": "England"},
    {"id": "2", "name": "J.R.R. Tolkien", "country": "England"},
    {"id": "3", "name": "George Orwell", "country": "India"},
]

books_data = [
    {"id": "1", "title": "Harry Potter", "year": 1997, "author_id": "1"},
    {"id": "2", "title": "The Hobbit", "year": 1937, "author_id": "2"},
    {"id": "3", "title": "1984", "year": 1949, "author_id": "3"},
]

@query.field("books")
def resolve_books(_, info):
    return books_data

@query.field("book")
def resolve_book(_, info, id):
    for book in books_data:
        if book["id"] == id:
            return book
    return None

# This is the KEY part — resolving the "author" field on a Book
@book_type.field("author")
def resolve_book_author(book, info):
    # "book" here is the PARENT — the book object that contains this author field
    # We use the book's author_id to find the matching author
    for author in authors_data:
        if author["id"] == book["author_id"]:
            return author
    return None

# Explanation:
# When someone queries:
#   { books { title author { name } } }
#
# Ariadne first calls resolve_books() to get the list of books.
# Then, for EACH book, it sees the "author" field is requested.
# It calls resolve_book_author() with that book as the first parameter.
# The function looks up the author using the book's author_id.
```

**Important:** When using `ObjectType`, you must pass it to `make_executable_schema`:

```python
# In app.py:
from resolvers import query, book_type

schema = make_executable_schema(type_defs, query, book_type)
```

**Query:**
```graphql
{
  books {
    title
    year
    author {
      name
      country
    }
  }
}
```

**Result:**
```json
{
  "data": {
    "books": [
      {
        "title": "Harry Potter",
        "year": 1997,
        "author": {
          "name": "J.K. Rowling",
          "country": "England"
        }
      },
      {
        "title": "The Hobbit",
        "year": 1937,
        "author": {
          "name": "J.R.R. Tolkien",
          "country": "England"
        }
      },
      {
        "title": "1984",
        "year": 1949,
        "author": {
          "name": "George Orwell",
          "country": "India"
        }
      }
    ]
  }
}
```

**The power:** In REST, you'd need two API calls. In GraphQL, one query gets everything!

---

## 5.5 Query Aliases

**Aliases** let you rename fields in the result. Useful when you query the same field multiple times.

```graphql
{
  firstBook: book(id: "1") {
    title
  }
  secondBook: book(id: "2") {
    title
  }
}
```

**Result:**
```json
{
  "data": {
    "firstBook": {
      "title": "Harry Potter"
    },
    "secondBook": {
      "title": "The Hobbit"
    }
  }
}
```

Without aliases, you can't query `book` twice in the same request because the names would conflict.

---

## 5.6 Practice Tasks for Chapter 5

1. Write a query that gets all books but only asks for `title` and `year`.
2. Write a query with an argument to find a book by its id.
3. Add a `booksByAuthor(author: String!): [Book!]!` query to your schema and write its resolver.
4. Try using aliases to get two different books in one query.
5. (Challenge) Add an optional `limit` argument to the `books` query.

---

# Chapter 6: Mutations in Detail

Mutations are the WRITE operations — creating, updating, and deleting data.

## 6.1 Create Data (Add)

We already built this, but let's understand it more deeply.

**Schema:**
```graphql
type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
}
```

**What this says:**
- There's a mutation called `add_book`
- It requires three inputs: title (text), author (text), year (number)
- It returns the newly created Book (so the user can see it was created)

**Resolver:**
```python
@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    global next_id

    new_book = {
        "id": str(next_id),
        "title": title,
        "author": author,
        "year": year,
    }

    books_data.append(new_book)
    next_id += 1

    return new_book
```

**Usage:**
```graphql
mutation {
  add_book(title: "Brave New World", author: "Aldous Huxley", year: 1932) {
    id
    title
    author
    year
  }
}
```

---

## 6.2 Update Data (Edit)

Let's add the ability to update a book's information.

**Add to Schema:**
```graphql
type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
    update_book(id: ID!, title: String, author: String, year: Int): Book
}
```

**Notice:** In `update_book`:
- `id: ID!` → Required (you MUST say which book to update)
- `title: String` → Optional (no `!`). You might not want to change the title.
- `author: String` → Optional
- `year: Int` → Optional
- Returns `Book` (no `!`) — might return null if the book doesn't exist

**Resolver:**
```python
@mutation.field("update_book")
def resolve_update_book(_, info, id, title=None, author=None, year=None):
    """
    Update a book's information.
    Only the fields that are provided will be changed.
    Fields that are not provided will stay the same.
    """
    # Find the book
    for book in books_data:
        if book["id"] == id:
            # Update only the fields that were provided
            if title is not None:
                book["title"] = title
            if author is not None:
                book["author"] = author
            if year is not None:
                book["year"] = year
            return book  # Return the updated book

    # Book not found
    return None

# Explanation:
#
# title=None, author=None, year=None
#   These have default values of None.
#   If the user doesn't provide a title, it stays None,
#   and we skip updating it (because of "if title is not None").
#   This way, you can update just the title without touching author or year.
#
# We loop through books_data, find the matching book, and update it.
# If no book is found, we return None.
```

**Usage — Update only the title:**
```graphql
mutation {
  update_book(id: "1", title: "Harry Potter and the Sorcerer's Stone") {
    id
    title
    author
    year
  }
}
```

**Result:**
```json
{
  "data": {
    "update_book": {
      "id": "1",
      "title": "Harry Potter and the Sorcerer's Stone",
      "author": "J.K. Rowling",
      "year": 1997
    }
  }
}
```

Only the title changed! Author and year stayed the same because we didn't provide them.

**Usage — Update multiple fields:**
```graphql
mutation {
  update_book(id: "1", title: "HP: Philosopher's Stone", year: 1998) {
    id
    title
    year
  }
}
```

---

## 6.3 Delete Data (Remove)

Let's add the ability to delete a book.

**Add to Schema:**
```graphql
type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
    update_book(id: ID!, title: String, author: String, year: Int): Book
    delete_book(id: ID!): Boolean!
}
```

**Notice:** `delete_book` returns `Boolean!` — either `true` (deleted successfully) or `false` (book not found).

**Resolver:**
```python
@mutation.field("delete_book")
def resolve_delete_book(_, info, id):
    """
    Delete a book by its ID.
    Returns True if deleted, False if the book was not found.
    """
    for i, book in enumerate(books_data):
        if book["id"] == id:
            books_data.pop(i)  # Remove the book at index i
            return True         # Deleted successfully

    return False  # Book not found

# Explanation:
#
# enumerate(books_data)
#   This Python function loops through the list and gives us BOTH
#   the index (position) and the item.
#   i = 0, book = {"id": "1", ...}
#   i = 1, book = {"id": "2", ...}
#   etc.
#
# books_data.pop(i)
#   Removes the item at position i from the list.
#
# If we find the book, we remove it and return True.
# If we don't find it, we return False.
```

**Usage:**
```graphql
mutation {
  delete_book(id: "2")
}
```

**Result:**
```json
{
  "data": {
    "delete_book": true
  }
}
```

**Try deleting a book that doesn't exist:**
```graphql
mutation {
  delete_book(id: "999")
}
```

**Result:**
```json
{
  "data": {
    "delete_book": false
  }
}
```

---

## 6.4 Complete Updated Files

Here's what your files should look like now with all mutations:

### schema.graphql
```graphql
type Book {
    id: ID!
    title: String!
    author: String!
    year: Int!
}

type Query {
    books: [Book!]!
    book(id: ID!): Book
}

type Mutation {
    add_book(title: String!, author: String!, year: Int!): Book!
    update_book(id: ID!, title: String, author: String, year: Int): Book
    delete_book(id: ID!): Boolean!
}
```

### resolvers.py
```python
from ariadne import QueryType, MutationType

query = QueryType()
mutation = MutationType()

books_data = [
    {"id": "1", "title": "Harry Potter", "author": "J.K. Rowling", "year": 1997},
    {"id": "2", "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": "3", "title": "1984", "author": "George Orwell", "year": 1949},
]

next_id = 4


# --- QUERIES ---

@query.field("books")
def resolve_books(_, info):
    return books_data

@query.field("book")
def resolve_book(_, info, id):
    for book in books_data:
        if book["id"] == id:
            return book
    return None


# --- MUTATIONS ---

@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    global next_id
    new_book = {
        "id": str(next_id),
        "title": title,
        "author": author,
        "year": year,
    }
    books_data.append(new_book)
    next_id += 1
    return new_book

@mutation.field("update_book")
def resolve_update_book(_, info, id, title=None, author=None, year=None):
    for book in books_data:
        if book["id"] == id:
            if title is not None:
                book["title"] = title
            if author is not None:
                book["author"] = author
            if year is not None:
                book["year"] = year
            return book
    return None

@mutation.field("delete_book")
def resolve_delete_book(_, info, id):
    for i, book in enumerate(books_data):
        if book["id"] == id:
            books_data.pop(i)
            return True
    return False
```

### app.py
```python
from ariadne import make_executable_schema, load_schema_from_path
from ariadne.asgi import GraphQL
from resolvers import query, mutation

type_defs = load_schema_from_path("schema.graphql")
schema = make_executable_schema(type_defs, query, mutation)
app = GraphQL(schema, debug=True)
```

---

## 6.5 Practice Tasks for Chapter 6

1. Add a book using the `add_book` mutation. Then query all books to verify it was added.
2. Update only the `year` of a book (without changing title or author).
3. Delete a book. Then query all books to confirm it's gone.
4. Try to update a book that doesn't exist. What happens?
5. Try to delete a book that doesn't exist. What does it return?
6. (Challenge) Add an `update_book` mutation that returns the updated `Book` instead of `Boolean`. Why might this be more useful?

---

# Chapter 7: Connect with SQLite Database

So far, we've been using a Python list as our "database." The problem? Every time you restart the server, your data is lost!

Let's connect to a **real database** — SQLite.

## 7.1 What is SQLite?

**SQLite** is a simple, lightweight database that comes built into Python. You don't need to install anything extra!

| Feature     | Description |
|-------------|-------------|
| **What**    | A database stored in a single file on your computer |
| **Install** | None needed — it comes with Python! |
| **File**    | Creates a `.db` file (like `books.db`) |
| **Best for**| Learning, small projects, prototypes |

### How is a database different from a Python list?

| Python List | SQLite Database |
|-------------|-----------------|
| Data disappears when server restarts | Data is saved permanently in a file |
| Stored in computer memory (RAM) | Stored on disk (hard drive) |
| Simple but temporary | Slightly more complex but permanent |

---

## 7.2 Create the Database File

Create a new file called `database.py`:

```python
# database.py — Sets up the SQLite database

import sqlite3

# sqlite3 is a Python module (built-in, no need to install).
# It lets us create and interact with SQLite databases.


def get_connection():
    """
    Create and return a connection to the database.

    A "connection" is like opening the door to the database.
    You need to open it before you can read or write data.
    """
    conn = sqlite3.connect("books.db")

    # sqlite3.connect("books.db")
    #   This opens (or creates) a database file called "books.db".
    #   If the file doesn't exist, SQLite will create it automatically.

    conn.row_factory = sqlite3.Row

    # conn.row_factory = sqlite3.Row
    #   This is a special setting. Normally, SQLite returns data as tuples:
    #     (1, "Harry Potter", "J.K. Rowling", 1997)
    #   With Row factory, it returns data as dictionary-like objects:
    #     {"id": 1, "title": "Harry Potter", "author": "J.K. Rowling", "year": 1997}
    #   This makes it much easier to work with GraphQL!

    return conn


def init_db():
    """
    Create the books table if it doesn't exist.
    Also add some sample data if the table is empty.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # conn.cursor()
    #   A "cursor" is like a pointer. It lets you execute SQL commands
    #   and read results. Think of it as a pen that writes and reads
    #   from the database.

    # Create the books table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)

    # SQL explanation:
    #
    # CREATE TABLE IF NOT EXISTS books (...)
    #   Create a table called "books" if it doesn't already exist.
    #   A TABLE is like a spreadsheet — rows and columns.
    #
    # id INTEGER PRIMARY KEY AUTOINCREMENT
    #   "id" is a column. It stores whole numbers (INTEGER).
    #   PRIMARY KEY means it's unique — no two rows have the same id.
    #   AUTOINCREMENT means the database will automatically assign
    #   the next number (1, 2, 3, ...) when you add a new row.
    #
    # title TEXT NOT NULL
    #   "title" is a column. It stores text (TEXT).
    #   NOT NULL means it cannot be empty.
    #
    # author TEXT NOT NULL → Same as title.
    # year INTEGER NOT NULL → Stores a whole number, cannot be empty.

    # Check if the table is empty
    cursor.execute("SELECT COUNT(*) FROM books")
    count = cursor.fetchone()[0]

    # SELECT COUNT(*) FROM books → "Count how many rows are in the books table"
    # cursor.fetchone() → Get the result
    # [0] → Get the first (and only) value from the result

    if count == 0:
        # Table is empty — add sample data
        sample_books = [
            ("Harry Potter", "J.K. Rowling", 1997),
            ("The Hobbit", "J.R.R. Tolkien", 1937),
            ("1984", "George Orwell", 1949),
        ]

        cursor.executemany(
            "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
            sample_books
        )

        # INSERT INTO books (title, author, year) VALUES (?, ?, ?)
        #   "Add a new row to the books table with these values"
        #   The ? marks are PLACEHOLDERS. They get replaced by the
        #   values in sample_books. This is called "parameterized queries"
        #   and it protects against SQL injection (a security attack).
        #
        # executemany() runs the INSERT for EACH tuple in sample_books.
        # So it adds all 3 books at once.

    conn.commit()  # Save all changes to the database file
    conn.close()   # Close the connection (close the door)

    # commit() → Actually writes the changes to the file.
    #            Without this, changes would be lost!
    # close() → Closes the connection to free up resources.


# Run init_db() when this file is imported
init_db()
```

---

## 7.3 Update Resolvers to Use SQLite

Now let's update `resolvers.py` to use the database instead of a Python list:

```python
# resolvers.py — Resolvers connected to SQLite database

from ariadne import QueryType, MutationType
from database import get_connection

query = QueryType()
mutation = MutationType()


# --- Helper function ---

def dict_from_row(row):
    """Convert a SQLite Row object to a regular dictionary."""
    if row is None:
        return None
    return dict(row)

# SQLite Row objects are dictionary-like but not exactly Python dicts.
# This function converts them to proper dicts for Ariadne to use.


# --- QUERIES ---

@query.field("books")
def resolve_books(_, info):
    """Get all books from the database."""
    conn = get_connection()                      # Open database connection
    cursor = conn.cursor()                       # Create a cursor
    cursor.execute("SELECT * FROM books")        # Run SQL query
    books = [dict_from_row(row) for row in cursor.fetchall()]  # Get all results
    conn.close()                                 # Close connection
    return books

# Step by step:
# 1. Open a connection to the database
# 2. Create a cursor to run commands
# 3. "SELECT * FROM books" → Get ALL columns (*) from the books table
# 4. cursor.fetchall() → Fetch ALL rows as a list
# 5. Convert each row to a dictionary
# 6. Close the connection
# 7. Return the list of books


@query.field("book")
def resolve_book(_, info, id):
    """Get one book by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE id = ?", (id,))
    book = dict_from_row(cursor.fetchone())
    conn.close()
    return book

# "SELECT * FROM books WHERE id = ?" → Get the book where id matches
# The (id,) is a TUPLE with one element. The comma is required!
#   (id,) → correct (a tuple with one element)
#   (id)  → WRONG (just parentheses around a value, not a tuple)
# cursor.fetchone() → Get just ONE result (not a list)


# --- MUTATIONS ---

@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    """Add a new book to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year)
    )
    conn.commit()  # Save the changes!

    # Get the newly created book (with its auto-generated ID)
    new_id = cursor.lastrowid  # Get the ID that was auto-generated
    cursor.execute("SELECT * FROM books WHERE id = ?", (new_id,))
    new_book = dict_from_row(cursor.fetchone())
    conn.close()
    return new_book

# cursor.lastrowid → After an INSERT, this gives you the ID of the new row.
# We then fetch that row to return the complete book object.


@mutation.field("update_book")
def resolve_update_book(_, info, id, title=None, author=None, year=None):
    """Update a book's information."""
    conn = get_connection()
    cursor = conn.cursor()

    # First, check if the book exists
    cursor.execute("SELECT * FROM books WHERE id = ?", (id,))
    book = cursor.fetchone()

    if book is None:
        conn.close()
        return None  # Book not found

    # Build the UPDATE query dynamically
    updates = []    # List of "column = ?" parts
    values = []     # List of values to fill in the ?

    if title is not None:
        updates.append("title = ?")
        values.append(title)
    if author is not None:
        updates.append("author = ?")
        values.append(author)
    if year is not None:
        updates.append("year = ?")
        values.append(year)

    if updates:  # Only run UPDATE if there's something to update
        values.append(id)  # Add the id for the WHERE clause
        sql = f"UPDATE books SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(sql, values)
        conn.commit()

    # Fetch and return the updated book
    cursor.execute("SELECT * FROM books WHERE id = ?", (id,))
    updated_book = dict_from_row(cursor.fetchone())
    conn.close()
    return updated_book

# This is more complex because we only update the fields that were provided.
# We build the SQL query piece by piece:
#   If title is given: "UPDATE books SET title = ? WHERE id = ?"
#   If title and year: "UPDATE books SET title = ?, year = ? WHERE id = ?"
#   etc.


@mutation.field("delete_book")
def resolve_delete_book(_, info, id):
    """Delete a book by its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (id,))
    conn.commit()

    deleted = cursor.rowcount > 0  # rowcount = how many rows were affected
    conn.close()
    return deleted

# "DELETE FROM books WHERE id = ?" → Remove the row with this id
# cursor.rowcount → Tells us how many rows were deleted
#   If 1 → The book was found and deleted (return True)
#   If 0 → No book with that id existed (return False)
```

---

## 7.4 Test the Database Version

Stop the server (Ctrl+C) and start it again:

```bash
uvicorn app:app --reload
```

Now test the same queries as before. The difference? **Data persists!**

1. Add a book using mutation
2. Stop the server (Ctrl+C)
3. Start the server again
4. Query all books — your added book is still there!

That's the power of using a real database.

---

## 7.5 Practice Tasks for Chapter 7

1. Create the `database.py` file and run the app. Check that `books.db` was created.
2. Add 2 books using mutations.
3. Stop and restart the server. Verify the books you added are still there.
4. Update a book's title. Query it again to confirm.
5. Delete a book. Query all books to confirm it's gone.
6. (Challenge) Open `books.db` with a SQLite viewer (like DB Browser for SQLite) and look at the data directly.

---

# Chapter 8: Build Final Mini Project — Simple Todo App

Let's build a complete Todo App from scratch! This will use everything we've learned.

## 8.1 What We're Building

A Simple Todo App where users can:
- **Create** a todo (add a new task)
- **Get all** todos (see the list)
- **Update** a todo (mark as completed, change title)
- **Delete** a todo

Each todo has:
- `id` — Unique identifier
- `title` — What the task is (e.g., "Buy groceries")
- `completed` — Whether it's done or not (true/false)
- `created_at` — When it was created

---

## 8.2 Project Structure

```
GraphqlAriadne/
│
├── todo_project/                ← New folder for our Todo App
│   ├── todo_schema.graphql      ← Schema for todos
│   ├── todo_resolvers.py        ← Resolvers for todos
│   ├── todo_database.py         ← Database setup for todos
│   └── todo_app.py              ← Main app file
│
├── schema.graphql               ← (Our Book API — keep it!)
├── resolvers.py                 ← (Our Book API — keep it!)
├── app.py                       ← (Our Book API — keep it!)
└── database.py                  ← (Our Book API — keep it!)
```

## 8.3 Step 1: Create the Todo Schema

Create a folder called `todo_project` and inside it, create `todo_schema.graphql`:

```graphql
# todo_schema.graphql — Schema for the Todo App

# What a Todo looks like
type Todo {
    id: ID!
    title: String!
    completed: Boolean!
    created_at: String!
}

# What users can READ
type Query {
    # Get all todos
    todos: [Todo!]!

    # Get only completed todos or only pending todos
    todosByStatus(completed: Boolean!): [Todo!]!

    # Get one todo by ID
    todo(id: ID!): Todo
}

# What users can CHANGE
type Mutation {
    # Create a new todo
    create_todo(title: String!): Todo!

    # Update a todo (change title or mark as completed)
    update_todo(id: ID!, title: String, completed: Boolean): Todo

    # Delete a todo
    delete_todo(id: ID!): Boolean!

    # Mark all todos as completed
    complete_all: Boolean!
}
```

**Line by line:**

- `type Todo` → Blueprint for a todo item
  - `id: ID!` → Unique identifier, required
  - `title: String!` → The task description, required
  - `completed: Boolean!` → true if done, false if not done, required
  - `created_at: String!` → Timestamp when created (stored as text)

- `type Query` → Reading operations
  - `todos` → Get ALL todos
  - `todosByStatus(completed: Boolean!)` → Filter by completed status
  - `todo(id: ID!)` → Get ONE specific todo

- `type Mutation` → Writing operations
  - `create_todo(title: String!)` → Create a new todo (only needs a title)
  - `update_todo(id: ID!, title: String, completed: Boolean)` → Update one or more fields
  - `delete_todo(id: ID!)` → Delete a todo
  - `complete_all` → Mark ALL todos as completed at once

---

## 8.4 Step 2: Create the Todo Database

Create `todo_project/todo_database.py`:

```python
# todo_database.py — Database setup for the Todo App

import sqlite3
from datetime import datetime

# datetime is a Python module for working with dates and times.
# We'll use it to record when a todo was created.


def get_connection():
    """Open a connection to the todo database."""
    conn = sqlite3.connect("todo_project/todo.db")
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the todos table if it doesn't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        )
    """)

    # New things here:
    #
    # completed BOOLEAN NOT NULL DEFAULT 0
    #   "completed" is a boolean (true/false).
    #   DEFAULT 0 means "if no value is given, set it to 0 (false)."
    #   In SQLite, 0 = false, 1 = true.
    #
    # created_at TEXT NOT NULL
    #   We store the timestamp as text (ISO format like "2024-01-15 10:30:00").

    # Add sample todos if table is empty
    cursor.execute("SELECT COUNT(*) FROM todos")
    count = cursor.fetchone()[0]

    if count == 0:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # datetime.now() → Gets the current date and time
        # .strftime("%Y-%m-%d %H:%M:%S") → Formats it as "2024-01-15 10:30:00"
        #   %Y = year (2024)
        #   %m = month (01)
        #   %d = day (15)
        #   %H = hour (10)
        #   %M = minute (30)
        #   %S = second (00)

        sample_todos = [
            ("Learn GraphQL", 0, now),
            ("Build a Todo App", 0, now),
            ("Practice Python", 1, now),  # This one is already completed (1 = true)
        ]

        cursor.executemany(
            "INSERT INTO todos (title, completed, created_at) VALUES (?, ?, ?)",
            sample_todos
        )

    conn.commit()
    conn.close()


# Initialize the database when this file is imported
init_db()
```

---

## 8.5 Step 3: Create the Todo Resolvers

Create `todo_project/todo_resolvers.py`:

```python
# todo_resolvers.py — Resolvers for the Todo App

from ariadne import QueryType, MutationType
from datetime import datetime

import sqlite3


def get_connection():
    """Open a connection to the todo database."""
    conn = sqlite3.connect("todo_project/todo.db")
    conn.row_factory = sqlite3.Row
    return conn


def row_to_dict(row):
    """Convert a database row to a dictionary.
    Also converts the 'completed' field from 0/1 to False/True.
    """
    if row is None:
        return None
    d = dict(row)
    # SQLite stores booleans as 0 and 1.
    # GraphQL expects Python True/False.
    # So we convert: 0 → False, 1 → True
    d["completed"] = bool(d["completed"])
    return d


# Create resolver containers
query = QueryType()
mutation = MutationType()


# ==========================================
# QUERY RESOLVERS (Reading data)
# ==========================================

@query.field("todos")
def resolve_todos(_, info):
    """Get all todos."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos ORDER BY id DESC")
    # ORDER BY id DESC → Show newest todos first (DESC = descending order)
    todos = [row_to_dict(row) for row in cursor.fetchall()]
    conn.close()
    return todos


@query.field("todosByStatus")
def resolve_todos_by_status(_, info, completed):
    """Get todos filtered by their completed status."""
    conn = get_connection()
    cursor = conn.cursor()
    # Convert Python True/False to SQLite 1/0
    completed_int = 1 if completed else 0
    cursor.execute(
        "SELECT * FROM todos WHERE completed = ? ORDER BY id DESC",
        (completed_int,)
    )
    todos = [row_to_dict(row) for row in cursor.fetchall()]
    conn.close()
    return todos


@query.field("todo")
def resolve_todo(_, info, id):
    """Get one todo by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos WHERE id = ?", (id,))
    todo = row_to_dict(cursor.fetchone())
    conn.close()
    return todo


# ==========================================
# MUTATION RESOLVERS (Changing data)
# ==========================================

@mutation.field("create_todo")
def resolve_create_todo(_, info, title):
    """Create a new todo."""
    conn = get_connection()
    cursor = conn.cursor()

    # Get current time
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO todos (title, completed, created_at) VALUES (?, ?, ?)",
        (title, 0, now)  # 0 = not completed (new todos start as not done)
    )
    conn.commit()

    # Get the newly created todo
    new_id = cursor.lastrowid
    cursor.execute("SELECT * FROM todos WHERE id = ?", (new_id,))
    new_todo = row_to_dict(cursor.fetchone())
    conn.close()
    return new_todo


@mutation.field("update_todo")
def resolve_update_todo(_, info, id, title=None, completed=None):
    """Update a todo's title and/or completed status."""
    conn = get_connection()
    cursor = conn.cursor()

    # Check if todo exists
    cursor.execute("SELECT * FROM todos WHERE id = ?", (id,))
    todo = cursor.fetchone()
    if todo is None:
        conn.close()
        return None

    # Build dynamic UPDATE query
    updates = []
    values = []

    if title is not None:
        updates.append("title = ?")
        values.append(title)

    if completed is not None:
        updates.append("completed = ?")
        values.append(1 if completed else 0)  # Convert bool to int

    if updates:
        values.append(id)
        sql = f"UPDATE todos SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(sql, values)
        conn.commit()

    # Return the updated todo
    cursor.execute("SELECT * FROM todos WHERE id = ?", (id,))
    updated_todo = row_to_dict(cursor.fetchone())
    conn.close()
    return updated_todo


@mutation.field("delete_todo")
def resolve_delete_todo(_, info, id):
    """Delete a todo by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM todos WHERE id = ?", (id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


@mutation.field("complete_all")
def resolve_complete_all(_, info):
    """Mark all todos as completed."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE todos SET completed = 1")
    conn.commit()
    affected = cursor.rowcount  # How many rows were updated
    conn.close()
    return affected > 0  # True if at least one todo was updated
```

---

## 8.6 Step 4: Create the Todo App

Create `todo_project/todo_app.py`:

```python
# todo_app.py — Main entry point for the Todo App

from ariadne import make_executable_schema, load_schema_from_path
from ariadne.asgi import GraphQL

# Import database setup (this runs init_db automatically)
import todo_database  # noqa: F401

# noqa: F401 tells code editors "I know I'm importing this without using it
# directly — it's intentional." We import it just so init_db() runs.

# Import resolvers
from todo_resolvers import query, mutation

# Load schema
type_defs = load_schema_from_path("todo_project/todo_schema.graphql")

# Create executable schema
schema = make_executable_schema(type_defs, query, mutation)

# Create app
app = GraphQL(schema, debug=True)
```

---

## 8.7 Step 5: Run the Todo App

From the **root** project folder (GraphqlAriadne), run:

```bash
uvicorn todo_project.todo_app:app --reload
```

**Note the dot notation:** `todo_project.todo_app` means "inside the `todo_project` folder, use the `todo_app.py` file."

If you get an import error, you might need to create an `__init__.py` file inside the `todo_project` folder:

```bash
touch todo_project/__init__.py
```

Or alternatively, you can `cd` into the folder and run from there:

```bash
cd todo_project
uvicorn todo_app:app --reload
```

---

## 8.8 Step 6: Test All Features

Open **http://127.0.0.1:8000** and try these:

### Test 1: Get All Todos

```graphql
{
  todos {
    id
    title
    completed
    created_at
  }
}
```

**Expected Result:**
```json
{
  "data": {
    "todos": [
      {
        "id": "3",
        "title": "Practice Python",
        "completed": true,
        "created_at": "2024-01-15 10:30:00"
      },
      {
        "id": "2",
        "title": "Build a Todo App",
        "completed": false,
        "created_at": "2024-01-15 10:30:00"
      },
      {
        "id": "1",
        "title": "Learn GraphQL",
        "completed": false,
        "created_at": "2024-01-15 10:30:00"
      }
    ]
  }
}
```

### Test 2: Create a New Todo

```graphql
mutation {
  create_todo(title: "Buy groceries") {
    id
    title
    completed
    created_at
  }
}
```

### Test 3: Mark a Todo as Completed

```graphql
mutation {
  update_todo(id: "1", completed: true) {
    id
    title
    completed
  }
}
```

### Test 4: Update a Todo's Title

```graphql
mutation {
  update_todo(id: "2", title: "Build an AWESOME Todo App") {
    id
    title
    completed
  }
}
```

### Test 5: Get Only Pending Todos

```graphql
{
  todosByStatus(completed: false) {
    id
    title
  }
}
```

### Test 6: Get Only Completed Todos

```graphql
{
  todosByStatus(completed: true) {
    id
    title
  }
}
```

### Test 7: Get One Specific Todo

```graphql
{
  todo(id: "1") {
    title
    completed
    created_at
  }
}
```

### Test 8: Delete a Todo

```graphql
mutation {
  delete_todo(id: "3")
}
```

### Test 9: Mark All as Completed

```graphql
mutation {
  complete_all
}
```

### Test 10: Verify All Are Completed

```graphql
{
  todos {
    id
    title
    completed
  }
}
```

---

## 8.9 Practice Tasks for Chapter 8

1. Create 5 new todos using mutations.
2. Mark 2 of them as completed.
3. Get only the pending (not completed) todos.
4. Delete one completed todo.
5. Update the title of a todo.
6. (Challenge) Add a new query called `todoCount` that returns the total number of todos. Hint: You'll need to add it to both the schema and resolvers.
7. (Challenge) Add a `delete_completed` mutation that deletes ALL completed todos at once.

---

# Chapter 9: Common Errors and Debugging

This chapter covers errors you'll likely encounter and how to fix them.

## 9.1 Server Won't Start

### Error: "ModuleNotFoundError: No module named 'ariadne'"

**What happened:** Ariadne is not installed, or you're not in the virtual environment.

**Fix:**
```bash
# Make sure your virtual environment is active
# You should see (venv) at the start of your terminal line

# If not active, activate it:
venv\Scripts\activate    # Windows CMD
source venv/bin/activate  # Mac/Linux

# Then install ariadne:
pip install ariadne uvicorn
```

### Error: "Error loading ASGI app. Could not import module 'app'"

**What happened:** You're running `uvicorn` from the wrong folder.

**Fix:** Make sure you're in the folder that contains `app.py`:
```bash
# Check your current folder
pwd

# Navigate to the correct folder
cd C:\Boopathi\GraphqlAriadne

# Now run uvicorn
uvicorn app:app --reload
```

### Error: "Address already in use"

**What happened:** The port 8000 is already being used (maybe by another server).

**Fix:** Use a different port:
```bash
uvicorn app:app --reload --port 8001
```

Then open `http://127.0.0.1:8001` in your browser.

---

## 9.2 Schema Errors

### Error: "GraphQLSyntaxError: Syntax Error: Expected Name, found }"

**What happened:** There's a syntax error in your `.graphql` file.

**Common causes:**
```graphql
# ❌ Missing colon
type Book {
    title String!    # Missing the : between title and String!
}

# ✅ Correct
type Book {
    title: String!
}
```

```graphql
# ❌ Wrong capitalization
type Book {
    title: string!   # Should be String, not string
    year: int!       # Should be Int, not int
}

# ✅ Correct — Types start with CAPITAL letters
type Book {
    title: String!
    year: Int!
}
```

```graphql
# ❌ Missing closing brace
type Book {
    title: String!
    year: Int!
# Missing the closing }

# ✅ Correct
type Book {
    title: String!
    year: Int!
}
```

### Error: "Unknown type 'Book'"

**What happened:** You referenced a type that doesn't exist in your schema.

**Fix:** Make sure you defined the type before using it:
```graphql
# ❌ Using Book before defining it, and forgetting to define it
type Query {
    books: [Book!]!
}
# Where is "type Book { ... }"? Missing!

# ✅ Define Book first (or anywhere in the same file)
type Book {
    id: ID!
    title: String!
}

type Query {
    books: [Book!]!
}
```

---

## 9.3 Resolver Errors

### Error: "Resolver for query 'xyz' returned None but field type is non-null"

**What happened:** Your resolver returned `None` (null) but the schema says the field can't be null (has `!`).

**Example:**
```graphql
# Schema says books MUST return a list (not null)
type Query {
    books: [Book!]!
}
```

```python
# Resolver accidentally returns None
@query.field("books")
def resolve_books(_, info):
    # Forgot to return! Python functions return None by default.
    pass  # ← This returns None!
```

**Fix:** Make sure your resolver always returns a value:
```python
@query.field("books")
def resolve_books(_, info):
    return books_data  # ← Always return something!
```

### Query Returns Null for Everything

**What happened:** The resolver name doesn't match the schema field name.

```graphql
# Schema
type Query {
    allBooks: [Book!]!
}
```

```python
# ❌ Wrong name — "books" doesn't match "allBooks"
@query.field("books")
def resolve_books(_, info):
    return books_data

# ✅ Correct — "allBooks" matches the schema
@query.field("allBooks")
def resolve_books(_, info):
    return books_data
```

### Error: "UnboundLocalError: local variable 'next_id' referenced before assignment"

**What happened:** You forgot `global` when trying to modify a variable inside a function.

```python
next_id = 4

# ❌ Missing global
@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    new_book = {"id": str(next_id), ...}
    next_id += 1  # ← Error! Python thinks this is a LOCAL variable
    return new_book

# ✅ Add global
@mutation.field("add_book")
def resolve_add_book(_, info, title, author, year):
    global next_id  # ← Now Python knows to use the OUTER variable
    new_book = {"id": str(next_id), ...}
    next_id += 1
    return new_book
```

---

## 9.4 Query/Playground Errors

### Error: "Cannot query field 'xyz' on type 'Query'"

**What happened:** You asked for a field that doesn't exist in the schema.

```graphql
# Schema only has "books" and "book"
type Query {
    books: [Book!]!
    book(id: ID!): Book
}

# ❌ This will fail — "allBooks" doesn't exist in the schema
{
  allBooks {
    title
  }
}

# ✅ Use the correct name
{
  books {
    title
  }
}
```

### Error: "Field 'xyz' argument 'id' of type 'ID!' is required but not provided"

**What happened:** You forgot to pass a required argument.

```graphql
# ❌ Missing the required "id" argument
{
  book {
    title
  }
}

# ✅ Provide the required argument
{
  book(id: "1") {
    title
  }
}
```

### Error: "Field 'books' of type '[Book!]!' must have a selection of subfields"

**What happened:** You asked for a field that returns an object type, but you didn't specify which sub-fields you want.

```graphql
# ❌ Missing field selection — books returns Book objects, not simple values
{
  books
}

# ✅ Specify which fields you want
{
  books {
    title
    author
  }
}
```

---

## 9.5 Database Errors

### Error: "sqlite3.OperationalError: no such table: books"

**What happened:** The database table wasn't created.

**Fix:** Make sure `init_db()` is called. Check your `database.py`:
```python
# At the bottom of database.py, make sure this exists:
init_db()
```

### Error: "sqlite3.OperationalError: database is locked"

**What happened:** Another process is using the database, or you forgot to close a connection.

**Fix:** Always close connections after use:
```python
conn = get_connection()
cursor = conn.cursor()
cursor.execute("SELECT * FROM books")
results = cursor.fetchall()
conn.close()  # ← ALWAYS close the connection!
```

---

## 9.6 Debugging Tips

### Tip 1: Use `debug=True`

In your `app.py`:
```python
app = GraphQL(schema, debug=True)
```
This shows detailed error messages in the playground. Very helpful while learning!

### Tip 2: Add Print Statements

Add `print()` calls in your resolvers to see what's happening:
```python
@query.field("books")
def resolve_books(_, info):
    print("resolve_books was called!")       # Check if the function runs
    print(f"books_data has {len(books_data)} items")  # Check the data
    return books_data
```

Check your terminal — the print output appears there (not in the browser).

### Tip 3: Check the Terminal for Errors

When something goes wrong, your terminal (where you ran `uvicorn`) will show error messages. Always check there!

### Tip 4: Test One Thing at a Time

Don't write everything at once. Build step by step:
1. Write one field in the schema
2. Write its resolver
3. Test it
4. Then add the next field

### Tip 5: Restart the Server

If things aren't working even though your code looks correct, try stopping (Ctrl+C) and restarting the server:
```bash
uvicorn app:app --reload
```

The `--reload` flag usually handles changes, but sometimes a full restart helps.

---

## 9.7 Practice Tasks for Chapter 9

1. Intentionally misspell a resolver field name and see what error you get.
2. Remove the `!` from a return type in the schema and return `None` from the resolver. What happens?
3. Try querying a field that doesn't exist. Read the error message carefully.
4. Add a `print()` statement to a resolver and find the output in your terminal.
5. Try running the server from the wrong folder. Read the error and fix it.

---

# Chapter 10: Final Summary + Interview Questions

## 10.1 Everything You Learned

Let's summarize the entire course:

### Core Concepts

| Concept      | What It Is | Analogy |
|-------------|------------|---------|
| **GraphQL** | A query language for APIs | The language you use to order food |
| **Schema**  | Defines your data structure and operations | The restaurant menu |
| **Type**    | A blueprint for your data | A form template |
| **Field**   | A single property of a type | A single box on the form |
| **Query**   | A request to READ data | "Show me the menu" |
| **Mutation**| A request to CHANGE data | "I'd like to order/cancel something" |
| **Resolver**| A function that handles requests | The waiter who fulfills your order |
| **Ariadne** | A Python library for building GraphQL servers | The restaurant management system |

### Schema Types

| Type      | Python Equivalent | Example |
|-----------|-------------------|---------|
| `String`  | `str`             | `"Hello"` |
| `Int`     | `int`             | `42` |
| `Float`   | `float`           | `3.14` |
| `Boolean` | `bool`            | `true` / `false` |
| `ID`      | `str`             | `"1"`, `"abc"` |

### Symbols

| Symbol | Meaning |
|--------|---------|
| `!`    | Non-null (required, never empty) |
| `[ ]`  | List (array) |
| `( )`  | Arguments (parameters) |

### Files We Created

| File               | Purpose |
|--------------------|---------|
| `schema.graphql`   | Defines data types, queries, and mutations |
| `resolvers.py`     | Python functions that handle each operation |
| `app.py`           | Ties everything together, starts the server |
| `database.py`      | Sets up and connects to the SQLite database |

### How They Connect

```
                    schema.graphql
                    (What can users ask for?)
                          |
                          v
resolvers.py -------> app.py -------> uvicorn (server)
(How to handle        (Combines          |
 each request)         everything)       v
     |                              http://127.0.0.1:8000
     v                              (Users send queries here)
database.py
(Where data lives)
```

---

## 10.2 REST vs GraphQL — Final Detailed Comparison

| Feature | REST API | GraphQL |
|---------|----------|---------|
| **Endpoints** | Many URLs (`/users`, `/posts`, `/comments`) | One URL (`/graphql`) |
| **Data fetching** | Server decides what to return | Client decides what to return |
| **Over-fetching** | Common — you get extra fields you don't need | Never — you specify exactly what you need |
| **Under-fetching** | Common — one endpoint may not give enough data | Never — one query can fetch related data |
| **Multiple resources** | Need multiple HTTP requests | One request can get everything |
| **HTTP methods** | Uses GET, POST, PUT, DELETE | Uses only POST (usually) |
| **Response format** | Usually JSON | Always JSON with `data` wrapper |
| **Error handling** | HTTP status codes (404, 500, etc.) | Always returns 200, errors in `errors` field |
| **Documentation** | Needs external tools (Swagger, etc.) | Self-documenting (schema IS the docs) |
| **Learning curve** | Easier for beginners | Slightly harder but more powerful |
| **Best for** | Simple CRUD apps, public APIs | Complex apps with many related data types |
| **Caching** | Easy (HTTP caching built-in) | More complex (need special tools) |

### When to Use REST:
- Simple apps with few data types
- Public APIs that many different clients use
- When HTTP caching is important
- When the team is more familiar with REST

### When to Use GraphQL:
- Apps with complex, related data (e.g., social media)
- Mobile apps (need to minimize data transfer)
- When different pages need different data from the same objects
- When you want a single endpoint for everything

---

## 10.3 Interview Questions and Answers

### Basic Level Questions

**Q1: What is GraphQL?**
> GraphQL is a query language for APIs that lets clients request exactly the data they need. Unlike REST, where the server decides what data to return, in GraphQL the client specifies the exact fields it wants.

**Q2: What is a Schema in GraphQL?**
> A Schema is the contract between the client and server. It defines all the types of data available, what queries (reads) are possible, and what mutations (writes) are possible. It's written in SDL (Schema Definition Language).

**Q3: What is the difference between a Query and a Mutation?**
> A Query is used to READ data (fetch/get information). A Mutation is used to CHANGE data (create, update, or delete information).

**Q4: What is a Resolver?**
> A Resolver is a function that handles a specific field in the schema. When a query or mutation is received, the resolver for that field is called to actually fetch or modify the data.

**Q5: What are the scalar types in GraphQL?**
> The 5 built-in scalar types are: String (text), Int (whole numbers), Float (decimal numbers), Boolean (true/false), and ID (unique identifier).

**Q6: What does the `!` symbol mean in GraphQL?**
> The `!` (exclamation mark) means the field is NON-NULL — it will always have a value and can never be null/empty.

**Q7: What does `[Book!]!` mean?**
> It means: a required list (outer `!`) of non-null Book objects (inner `!`). The list itself always exists (even if empty), and every item in the list is a valid Book.

---

### Intermediate Level Questions

**Q8: What is over-fetching and under-fetching?**
> Over-fetching: Getting more data than you need (e.g., requesting a user and getting all 20 fields when you only need the name).
> Under-fetching: Not getting enough data in one request and needing multiple requests to get everything you need.
> GraphQL solves both problems by letting the client specify exactly what data it needs.

**Q9: What is Ariadne and why use it?**
> Ariadne is a schema-first Python library for building GraphQL servers. "Schema-first" means you write the schema in a separate `.graphql` file using SDL, then write Python resolvers to handle each field. This separates the API contract from the implementation.

**Q10: How does a resolver connect to the schema?**
> The resolver is connected through the field name. The decorator `@query.field("books")` tells Ariadne that this function should be called when the `books` field in the Query type is requested. The names must match exactly.

**Q11: What are the two required parameters in every resolver function?**
> Every resolver receives: (1) `obj` or `_` — the parent/root object (for top-level resolvers this is None), and (2) `info` — a GraphQL ResolveInfo object containing information about the execution state of the query.

**Q12: How do arguments work in GraphQL?**
> Arguments are like function parameters. They are defined in the schema: `book(id: ID!): Book`. When a client sends the query `{ book(id: "1") { title } }`, the `id` value is automatically passed to the resolver function as a parameter.

**Q13: Can you have multiple queries in a single request?**
> Yes! You can request multiple fields in one query:
> ```graphql
> {
>   books { title }
>   book(id: "1") { author }
> }
> ```
> Both will be resolved and returned in a single response.

---

### Advanced Level Questions

**Q14: What is the N+1 problem in GraphQL?**
> The N+1 problem occurs with nested resolvers. If you fetch 10 books and each book has an author, the books resolver runs once (1 query), then the author resolver runs for each book (10 queries) = 11 total database queries. The solution is to use DataLoaders, which batch multiple requests into one.

**Q15: What is a DataLoader?**
> A DataLoader is a utility that batches and caches database requests. Instead of making 10 separate queries for 10 authors, a DataLoader collects all 10 IDs and makes ONE query to fetch all authors at once.

**Q16: What is schema-first vs code-first approach?**
> Schema-first (used by Ariadne): You write the schema in SDL (a `.graphql` file), then write resolvers. The schema is the source of truth.
> Code-first (used by libraries like Strawberry or Graphene): You define the schema using Python code (classes and decorators). The code generates the schema.

**Q17: How does GraphQL handle errors?**
> GraphQL always returns HTTP 200 (even for errors). Errors are included in an `errors` array in the response:
> ```json
> {
>   "data": null,
>   "errors": [{"message": "Book not found", "locations": [...], "path": [...]}]
> }
> ```

**Q18: What is introspection in GraphQL?**
> Introspection is GraphQL's ability to describe its own schema. Clients can query the schema itself to discover what types, queries, and mutations are available. The GraphQL Playground uses introspection to provide auto-complete and documentation.

**Q19: What is the difference between `null` and `[]` (empty list)?**
> `null` means "no data exists" or "not found." `[]` (empty list) means "data exists but there are zero items." In schema terms: a field returning `[Book!]!` will return `[]` (empty list) when there are no books, never `null`.

**Q20: How would you add authentication to a GraphQL API?**
> Authentication can be added through middleware or by checking the `info.context` in resolvers. The context can contain the current user's information (from a JWT token or session). In Ariadne, you can pass context to the GraphQL app and check it in resolvers.

---

## 10.4 Quick Command Reference

| What You Want To Do | Command |
|---------------------|---------|
| Create virtual environment | `python -m venv venv` |
| Activate venv (Windows CMD) | `venv\Scripts\activate` |
| Activate venv (Mac/Linux) | `source venv/bin/activate` |
| Install libraries | `pip install ariadne uvicorn` |
| Run the server | `uvicorn app:app --reload` |
| Run on different port | `uvicorn app:app --reload --port 8001` |
| Stop the server | `Ctrl + C` |
| Deactivate venv | `deactivate` |

---

## 10.5 Quick GraphQL Syntax Reference

```graphql
# Simple query
{
  books {
    title
  }
}

# Query with argument
{
  book(id: "1") {
    title
    author
  }
}

# Mutation (create)
mutation {
  add_book(title: "New Book", author: "Author", year: 2024) {
    id
    title
  }
}

# Mutation (update)
mutation {
  update_book(id: "1", title: "Updated Title") {
    id
    title
  }
}

# Mutation (delete)
mutation {
  delete_book(id: "1")
}

# Multiple queries at once
{
  allBooks: books {
    title
  }
  specificBook: book(id: "1") {
    author
  }
}
```

---

## 10.6 What to Learn Next

Now that you've completed this course, here's your learning path:

1. **Subscriptions** — Real-time data updates using WebSockets
2. **Input Types** — Group mutation arguments into reusable objects
3. **Enums** — Define a fixed set of allowed values (like status: ACTIVE, INACTIVE)
4. **Interfaces & Unions** — Advanced type system features
5. **DataLoaders** — Solve the N+1 problem with batching
6. **Authentication & Authorization** — Secure your API
7. **File Uploads** — Handle file uploads via GraphQL
8. **Pagination** — Handle large datasets efficiently (cursor-based, offset-based)
9. **Testing** — Write tests for your GraphQL resolvers
10. **Deploy** — Deploy your GraphQL API to the cloud (Heroku, Railway, AWS)

---

## 10.7 Final Practice Challenge

Build a **Student Management System** with GraphQL:

**Requirements:**
1. Each student has: id, name, email, grade (Int), is_active (Boolean)
2. Queries:
   - Get all students
   - Get one student by ID
   - Get students by grade
   - Get only active students
3. Mutations:
   - Add a student
   - Update a student's grade
   - Deactivate a student (set is_active to false)
   - Delete a student
4. Use SQLite for data storage

This project will test everything you've learned in this course!

---

> **Congratulations!** You have completed the full GraphQL with Python & Ariadne course.
> You now know how to:
> - Understand GraphQL concepts
> - Write schemas
> - Build resolvers
> - Create queries and mutations
> - Connect to a database
> - Debug common errors
> - Answer interview questions
>
> Keep building, keep learning, and keep practicing!

---

*End of Course*
