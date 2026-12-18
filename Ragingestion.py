from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient
import certifi
api_key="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"
loader=TextLoader("example.txt")
documents=loader.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
docs=text_splitter.split_documents(documents)
print(docs)
embeddings=OpenAIEmbeddings(api_key=api_key)
client=MongoClient("mongodb+srv://np91064509_db_user:newadmin@admin.7xymlba.mongodb.net/",tls=True,
    tlsCAFile=certifi.where(),
    )

db=client["LDRPRag"]
collection=db["textDoc"]

for doc in docs:
    embedding = embeddings.embed_query(doc.page_content)
    document_data={
        "text": doc.page_content,
        "embedding":embedding
    }
    collection.insert_one(document_data)

print("Documents ingested and stored in MongoDB")


