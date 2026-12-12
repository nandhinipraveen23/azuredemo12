
from config import (
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_USER,
    MYSQL_PASSWORD,
    MYSQL_DATABASE,
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    OLLAMA_EMBEDDING_MODEL
)

import mysql.connector

from langchain_ollama import (
    ChatOllama,
    OllamaEmbeddings
)


# --------------------------------
# 1. Test MySQL
# --------------------------------

def test_mysql():

    connection = None

    try:

        connection = mysql.connector.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE
        )

        cursor = connection.cursor()

        cursor.execute("SELECT DATABASE()")

        result = cursor.fetchone()

        print("\nMYSQL CONNECTED SUCCESSFULLY!")

        print("Database:", result[0])

        cursor.close()

    except Exception as e:

        print("\nMYSQL CONNECTION FAILED!")

        print(e)

    finally:

        if connection and connection.is_connected():
            connection.close()


# --------------------------------
# 2. Test Qwen3 LLM
# --------------------------------

def test_ollama():

    try:

        llm = ChatOllama(
            model=OLLAMA_MODEL,
            base_url=OLLAMA_BASE_URL,
            temperature=0
        )

        response = llm.invoke(
            "Explain Employee Assistant in one sentence."
        )

        print("\nOLLAMA CONNECTED SUCCESSFULLY!")

        print("Model:", OLLAMA_MODEL)

        print("Response:", response.content)

    except Exception as e:

        print("\nOLLAMA CONNECTION FAILED!")

        print(e)


# --------------------------------
# 3. Test Embedding Model
# --------------------------------

def test_embeddings():

    try:

        embeddings = OllamaEmbeddings(
            model=OLLAMA_EMBEDDING_MODEL,
            base_url=OLLAMA_BASE_URL
        )

        vector = embeddings.embed_query(
            "Employee leave policy"
        )

        print("\nEMBEDDING MODEL WORKING!")

        print("Model:", OLLAMA_EMBEDDING_MODEL)

        print("Vector dimensions:", len(vector))

        print("First five values:", vector[:5])

    except Exception as e:

        print("\nEMBEDDING TEST FAILED!")

        print(e)


# --------------------------------
# Main program
# --------------------------------

if __name__ == "__main__":

    test_mysql()

    test_ollama()

    test_embeddings()
