from langchain_groq import (
ChatGroq
)

from langchain_classic.memory import (
ConversationBufferMemory
)

from langchain_classic.chains import (
ConversationalRetrievalChain
)



def create_chain(vector):

    llm = (
        ChatGroq(

            model=
            "llama-3.3-70b-versatile",

            temperature=
            0
        )
    )

    memory = (
        ConversationBufferMemory(

            return_messages=
            True,

            memory_key=
            "chat_history"
        )
    )

    chain = (

        ConversationalRetrievalChain

        .from_llm(

            llm=
            llm,

            retriever=

            vector
            .as_retriever(),

            memory=
            memory
        )
    )

    return chain