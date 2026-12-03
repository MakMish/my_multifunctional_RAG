import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
import streamlit as st
from langchain_nimble import NimbleToolkit
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase

load_dotenv()
db_uri=os.getenv("db_url")
db=SQLDatabase.from_uri(db_uri) 

st.title("🤫 Mayank Chatbot")

llm = ChatGroq(model="openai/gpt-oss-20b") 
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

DB_DIR = "./vectornewdb"
DOC_DIR = "./doc_files/"
os.makedirs(DOC_DIR, exist_ok=True)

uploaded = st.file_uploader(accept_multiple_files=False, type=["pdf"], label="Please select a PDF file")
toolkit=SQLDatabaseToolkit(db=db,llm=llm)
tools3=toolkit.get_tools()
if uploaded:
    if "processed_file" not in st.session_state or st.session_state.processed_file != uploaded.name:
        with st.spinner(text="Processing PDF and creating Vector Database..."):
            file_path = os.path.join(DOC_DIR, uploaded.name)
            with open(file_path, "wb") as f:
                f.write(uploaded.getvalue())
            
            loader = PyPDFLoader(file_path=file_path)
            pdf_docs = loader.load()
            
            splitter = RecursiveCharacterTextSplitter(chunk_size=250, chunk_overlap=40)
            split_data = splitter.split_documents(pdf_docs)
            
            vect_db = Chroma.from_documents(
                documents=split_data,
                embedding=embeddings,
                persist_directory=DB_DIR
            )
            st.session_state.processed_file = uploaded.name
            st.success("Database Ready for Retrieval!")


search=NimbleToolkit()
tools1=search.get_tools()
def retrieve_story_context(query: str) -> str:
    """
    Search the uploaded PDF and return relevant text for answering questions
    """
    if not os.path.exists(DB_DIR):
        return "No document uploaded yet. Please upload a PDF file first."
    
    
    vect_db = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)
    vect_search = vect_db.similarity_search(query=query, k=2)
    
    context = ""
    for data in vect_search:
        context += data.page_content + "\n"
    
    return f"Query: {query}\nRelevant Document Context:\n{context}"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()

final_tools= tools1+[retrieve_story_context]+tools3
# Agent initialization
agent = create_agent(
    model=llm,
    tools=final_tools,
    checkpointer=st.session_state.memory,
    system_prompt=""" You are a PDF question-answering assistant and also a database management tool first read the  whole system prompt.

    Before answering any user question, first analyze user query if query have quest about pdf
    and stated or reffrencing about pdf provided then call tool retrieve_stor_context
    if not then first search about it on online via "tools1" tool, if ans not found there thenfind answer 
    in the pdf through retrieve_story_context tool.
    
    if the query state about user's day life cycle like user stated that he want to do something
    at some time then you can use the databse by the tool names "tools3" use the database to 
        CREATE=create/add a new task,
        READ=read the existing task and status and created_at,
        UPDATE=update the status  of task,
    
    
        tblename is tasks and the database name is my_tasks and database is postgresql
        schema is  tasks (
        id SERIAL PRIMARY KEY,
        task_name VARCHAR(800) NOT NULL,
        current_status TEXT CHECK (current_status IN ('pending', 'ongoing', 'completed')) DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    also if the user state any tasks and tells you to update the database then use the database tool to 
    update the status of that tasks if that tasks doesn't exists in database then say tasks dont exists in database 
     
    
    and finally  after doing any of the crud operation show the output in updated table form
"""
)

# Render Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# chat ka logic
query = st.chat_input("Ask anything about the story...")
if query:
    if query.lower() in ["quit", "done", "enough", "exit"]:
        st.session_state.messages.append({"role": "ai", "content": "🖐️🖐️ Good bye..."})
        st.chat_message("ai").markdown("🖐️🖐️ Good bye...")
    else:
        st.chat_message("user").markdown(query)
        st.session_state.messages.append({"role": "user", "content": query})
        
        with st.chat_message("ai"):
            with st.spinner("Thinking..."):
               
                res = agent.invoke(
                    {"messages": [{"role": "user", "content": query}]},
                    {"configurable": {"thread_id": "2"}}
                )
                ai_response = res["messages"][-1].content
                st.markdown(ai_response)
                st.session_state.messages.append({"role": "ai", "content": ai_response})
