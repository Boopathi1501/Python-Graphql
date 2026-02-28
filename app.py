# app.py
# This is the main file. It ties everything together and starts the server.

# --- STEP 1: Import the tools we need ---

from ariadne import make_executable_schema, load_schema_from_path
from ariadne.asgi import GraphQL

# --- STEP 2: Import our resolvers ---
from resolvers import query, mutation

# --- STEP 3: Load the schema from our file ---

type_defs = load_schema_from_path("schema.graphql")

# --- STEP 4: Combine schema + resolvers into an executable schema ---

schema = make_executable_schema(type_defs, query, mutation)

# --- STEP 5: Create the GraphQL app ---

app = GraphQL(schema, debug=True)
