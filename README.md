# Advanced PDF RAG

This project implements an advanced Retrieval-Augmented Generation (RAG) system for querying information from PDF documents. It leverages a powerful stack of technologies to provide a seamless and efficient experience for extracting insights from your PDFs.

## Features

- **PDF Ingestion:** Upload PDF files through a user-friendly web interface.
- **Intelligent Chunking:** PDFs are intelligently split into smaller, manageable chunks for efficient processing.
- **Vector Embeddings:** Google's Gemini model is used to generate high-quality vector embeddings for each chunk.
- **Vector Storage:** Embeddings are stored in a Qdrant vector database for fast and scalable similarity searches.
- **Question Answering:** Ask questions about your PDFs and receive concise, context-aware answers.
- **Web Interface:** A Streamlit-based web application provides an intuitive interface for uploading PDFs and asking questions.
- **Asynchronous Workflows:** The `inngest` library is used to manage the PDF ingestion and question-answering workflows asynchronously.

## How it Works

The system follows a two-stage process:

1.  **Ingestion:**
    - When a PDF is uploaded, it is first split into smaller text chunks.
    - Each chunk is then converted into a vector embedding using the Gemini embedding model.
    - These embeddings, along with the original text and metadata, are stored in a Qdrant vector database.

2.  **Querying:**
    - When a user asks a question, the question is also converted into a vector embedding.
    - This embedding is used to perform a similarity search in the Qdrant database, retrieving the most relevant text chunks from the PDFs.
    - The retrieved chunks are then passed as context to a large language model (Gemini), which generates a concise and accurate answer to the user's question.

## Getting Started

### Prerequisites

- Python 3.13 or higher
- uv for dependency management
- A running instance of [Qdrant](https://qdrant.tech/documentation/quick-start/)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Avaneesh-Chopdekar/advanced-pdf-chat.git
    cd advanced-pdf-chat
    ```

2.  **Set up your environment:**
    - Create a `.env` file in the root of the project.
    - Add your Gemini API key to the `.env` file:

      ```
      GEMINI_API_KEY="your-gemini-api-key"
      ```

### Running the Application

1.  **Start the FastAPI and Inngest server:**

    ```bash
    uvicorn main:app --reload
    ```

2.  **Run the Streamlit web interface:**

    ```bash
    uv run streamlit run streamlit_app.py
    ```

3.  Open your web browser and navigate to the URL provided by Streamlit (usually `http://localhost:8501`).

## Dependencies

This project relies on the following key libraries:

- [FastAPI](https://fastapi.tiangolo.com/): For building the backend API.
- [Streamlit](https://streamlit.io/): For creating the interactive web interface.
- [Inngest](https://www.inngest.com/): For managing asynchronous workflows.
- [Qdrant](https://qdrant.tech/): As the vector database for storing and searching embeddings.
- [LlamaIndex](https://www.llamaindex.ai/): For PDF parsing and text splitting.
- [Google Gemini](https://ai.google.dev/): For generating text embeddings and answering questions.
