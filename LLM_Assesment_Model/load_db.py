from langchain_community.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
import nltk
import openai 
import os
import shutil
import magic
openai.api_key = os.getenv('OPENAI_API_KEY')


CHROMA_PATH = "/Users/abdelazimlokma/Desktop/Model/chromadb"
DATA_PATH = "/Users/abdelazimlokma/Desktop/Model/raw_db_data"

load_dotenv()


def main():
    generate_data_store()
   
def generate_data_store():
    documents = load_documents()
    chunks = split_text(documents)
    save_to_chroma(chunks) 
    
def load_documents():
    """reads markdown files and converts them to documents"""
    loader = DirectoryLoader(DATA_PATH, glob="*.md")
    documents = loader.load()
    return documents
    #documents contain additional meta data (such as source file name)


def split_text(documents: list[Document]):
    """Splits documents into chucks of a size, allowing 
    for more efficient retrieval"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, #in characters
        chunk_overlap=100,
        length_function=len,
        add_start_index=True,
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Split {len(documents)} documents into {len(chunks)} chunks.")

    #pick a random chunk and print out its content/metadata 
    # document = chunks[10] 
    # print(document.page_content)
    # print(document.metadata)

    return chunks

def save_to_chroma(chunks: list[Document], rebuild_db=False):
    """Saves chunks to chroma DB, deletes existing DB if reconstruction
    if necessary"""
    # Clear out the database first.
    if os.path.exists(CHROMA_PATH) and rebuild_db:
        shutil.rmtree(CHROMA_PATH)

    # Create a new DB from the documents.
    #TODO: Switch out embedding function if using other model
    db = Chroma.from_documents(
        chunks, OpenAIEmbeddings(openai_api_key=openai.api_key), persist_directory=CHROMA_PATH
    )
    db.persist()
    print(f"Saved {len(chunks)} chunks to {CHROMA_PATH}.")


if __name__ == "__main__":
    main()