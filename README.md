
# Smart PDF AI Assistant

## About the Project
Smart PDF AI Assistant is an AI-powered application that allows users to upload PDF documents and ask questions about their content.

The application uses Retrieval-Augmented Generation (RAG) to find relevant information from uploaded PDF files and generate answers using Gemini AI.

## Features
- Upload PDF documents
- Extract text from PDFs
- Split text into chunks
- Generate embeddings
- Store embeddings in Pinecone
- Search relevant information
- Generate answers using Gemini AI
- Chat history
- Clear chat option

## Technologies Used
- Python
- Streamlit
- Google Gemini AI
- Pinecone
- Sentence Transformers
- PyPDF
- Python Dotenv

## Sample PDF
A sample story PDF, The Lion and the Mouse, is included in the `sample_data` folder for testing.

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file and add your API keys:

```text
GEMINI_API_KEY=your_gemini_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

## Run the Application

```bash
streamlit run app.py
```

## Project Author
Created as a Python AI project.