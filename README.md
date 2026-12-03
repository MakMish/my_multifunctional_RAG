
# 🤖 Multifunctional RAG Application

An AI-powered multifunctional assistant built using **RAG, LLMs, Tool Calling, Streamlit, and PostgreSQL**. It can retrieve information from uploaded PDF documents, search the web for real-time answers, and interact with a PostgreSQL database through natural-language queries.

## 🎥 Demo Video

[![Watch Demo](https://img.shields.io/badge/Watch-Demo%20Video-red?style=for-the-badge&logo=youtube)](DEMO_VIDEO_LINK_HERE)

**Demo:** [Click here to watch the application demo](DEMO_VIDEO_LINK_HERE)

## 🚀 Features

### 1. 📄 PDF-Based RAG
- Accepts PDF documents as context.
- Extracts and processes document content.
- Retrieves relevant information based on user queries.
- Generates context-aware answers using an LLM.

### 2. 🔧 AI Tool Calling
- Uses tool calling to decide which tools are relevant to a user's query.
- Dynamically routes tasks to the appropriate tools.
- Combines multiple capabilities in a single assistant.

### 3. 🌐 Online Web Search
- Searches the internet using an integrated search tool.
- Provides answers based on online search results.
- Useful for queries requiring information beyond the uploaded documents.

### 4. 🗄️ PostgreSQL Database Assistant
- Understands database-related requests in natural language.
- Generates SQL queries based on user instructions.
- Creates and interacts with a PostgreSQL `todo` database.
- Executes database operations based on the user's query.

### 5. 💬 Streamlit Interface
- Interactive chat-based interface.
- Displays AI-generated responses.
- Supports user queries and PDF-based context.

## 🛠️ Tech Stack

- **Language:** Python
- **LLM:** Gemini API
- **RAG Framework:** LangChain
- **Vector Database:** ChromaDB
- **Frontend:** Streamlit
- **Database:** PostgreSQL
- **Tools:** Web Search, Database Query Tool
- **Deployment:** Render

## ⚙️ Application Workflow

1. User enters a query through the Streamlit interface.
2. The AI assistant understands the query and determines the appropriate tool.
3. Depending on the query, it can:
   - Retrieve relevant information from uploaded PDFs.
   - Search online for relevant information.
   - Generate and execute PostgreSQL queries.
4. The selected tool returns its result.
5. The assistant processes the result and displays the final response in Streamlit.

## 📂 Project Structure

```text
my_multifunctional_RAG/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
│
├── utils/
│   └── ...
│
└── ...
```

*Update this structure according to your actual project files.*

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
DATABASE_URL=your_postgresql_database_url
```

Add any additional environment variables required by your implementation.

## 💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MakMish/my_multifunctional_RAG.git
cd my_multifunctional_RAG
```

### 2. Create a Virtual Environment

```bash
python -m venv ENV
```

Activate it on Windows:

```bash
ENV\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create your `.env` file and add the required API keys and PostgreSQL connection details.

### 5. Run the Application

```bash
streamlit run app.py
```

## 🔮 Future Improvements

- Improved retrieval accuracy and document processing.
- More specialized AI tools.
- Enhanced database query validation.
- Conversation memory and better context management.
- Improved UI and deployment scalability.

## 👨‍💻 Author

**Mayank Mishra**

- GitHub: [@MakMish](https://github.com/MakMish)
- LinkedIn: [Mayank Mishra](https://www.linkedin.com/in/mayank-mishra-191460402/)

---

⭐ If you find this project interesting, consider giving it a star!
