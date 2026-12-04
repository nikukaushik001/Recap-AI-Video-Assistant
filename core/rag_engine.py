import os
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from core.vector_store import build_vector_store, load_vector_store, get_retriever

def get_llm():
    return ChatMistralAI(
        model="mistral-small-latest",
        mistral_api_key=os.getenv("MISTRAL_API_KEY"),
        temperature=0.3,
    )

def format_docs(docs):
    return "\n\n".join([doc.page_content for doc in docs])

def build_rag_chain(transcript: str, collection_name: str = "meeting_transcript"):
    """
    Build the RAG pipeline:
    1. Chunk and embed transcript -> Vector Store
    2. Setup Retriever
    3. Construct LLM Chain
    """
    vector_store = build_vector_store(transcript, collection_name=collection_name)
    chain = load_rag_chain(vector_store, collection_name=collection_name)
    return chain

def load_rag_chain(vector_store=None, collection_name: str = "meeting_transcript"):
    """
    Rebuild the chain from existing vector store or by loading from disk.
    """
    if vector_store is None:
        vector_store = load_vector_store(collection_name=collection_name)
    
    retriever = get_retriever(vector_store, k=4)
    llm = get_llm()
    
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are an expert meeting assistant. Answer the user's question 
based ONLY on the meeting transcript context provided below.

If the answer is not found in the context, say: 
"I could not find this information in the meeting transcript."

Always be concise and precise. If quoting someone, mention it clearly.

Context from meeting transcript:
{context}""",
        ),
        ("human", "{question}"),
    ])

    rag_chain = (
        {
            "context": retriever | RunnableLambda(format_docs),
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain

def ask_question(rag_chain, question: str) -> str:
    print(f"Question: {question}")
    answer = rag_chain.invoke(question)
    print(f"Answer: {answer}")
    return answer
