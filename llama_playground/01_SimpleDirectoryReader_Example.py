from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

# Read the documents in folder
documents = SimpleDirectoryReader("data").load_data()

# Generate vector index from docs
index = VectorStoreIndex.from_documents(documents)

# Query from engine and print
query_engine = index.as_query_engine()
response = query_engine.query("Some question about the data should go here")
print(response)
