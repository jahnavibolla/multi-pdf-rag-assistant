from langchain_text_splitters import (
RecursiveCharacterTextSplitter
)

from langchain_huggingface import (
HuggingFaceEmbeddings
)

from langchain_community.vectorstores import (
Chroma
)


def create_vector_db(documents):

    splitter = (
        RecursiveCharacterTextSplitter(

            chunk_size=1000,

            chunk_overlap=200
        )
    )

    chunks = (
        splitter
        .split_documents(
            documents
        )
    )

    embedding = (
        HuggingFaceEmbeddings(

            model_name=

            "sentence-transformers/all-MiniLM-L6-v2"
        )
    )

    vector = (
        Chroma
        .from_documents(

            documents=
            chunks,

            embedding=
            embedding,

            persist_directory=
            "chroma_db"
        )
    )

    return vector