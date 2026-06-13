# chatbot

A Flask-based multilingual chatbot application that leverages OpenAI's GPT-3.5 Turbo model alongside LangChain and FAISS for vector search to provide store layout and product location assistance.

## Overview

This project implements a conversational AI assistant called "Capri Assistant" designed to answer user questions related to store layouts and product locations. It processes user queries in English and Spanish, uses a CSV data source to build contextual embeddings with LangChain and FAISS, and responds concisely in the language used. The chatbot is accessible through a web interface built with Flask and Bootstrap.

## Features

- Multilingual chatbot supporting English and Spanish queries.
- Uses OpenAI GPT-3.5 Turbo model for intelligent conversational responses.
- Context-aware replies based on store layout and product data from a CSV file.
- Semantic search using LangChain embeddings with FAISS vector store for enhanced relevance.
- Special commands like "Shop Online" to list products and locations.
- Responsive web interface with voice input and chat features.
- Language detection and seamless language switching.
- Easily deployable Flask backend serving the application.

## Tech Stack

- Python 3
- Flask (Web framework)
- OpenAI API (GPT-3.5 Turbo model)
- LangChain (Embeddings and vector store integration)
- FAISS (Vector similarity search)
- pandas (Data processing)
- langdetect (Language detection)
- Bootstrap 5 (UI styling)
- JavaScript (Client-side interactivity)

## Folder Structure

```
├── app.py                 # Main Flask application and chatbot backend
├── requirements.txt       # Python dependencies
├── data.csv               # Store layout and product CSV data
├── templates/
│   └── index.html         # HTML template for the frontend UI
└── static/
    └── logo.png           # Brand logo image used in UI (implied)
```

- `app.py`: Contains server code for the chatbot including data loading, embedding creation, request handling, and OpenAI communication.
- `requirements.txt`: Lists all Python packages required to run the app.
- `data.csv`: External CSV file with store and product information used to build the knowledge base.
- `templates/index.html`: Frontend template providing the chat interface with Bootstrap-based styling and client-side scripting.
- `static/`: Folder typically storing static assets such as images (logo.png referenced in template).

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/chatbot.git
   cd chatbot
   ```

2. Install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Place your `data.csv` file in the project root directory.

4. (Optional but recommended) Set your OpenAI API key as an environment variable instead of using the inline key in `app.py` for security.

## Usage

1. Run the Flask application:

   ```bash
   python app.py
   ```

2. Open your browser and navigate to:

   ```
   http://localhost:5000/
   ```

3. Use the chat interface to interact with the Capri Assistant by typing messages or using voice input.

4. Special commands such as `Shop Online` will list the full store product catalog with locations.

5. The chatbot detects and responds in English or Spanish depending on your input language for a seamless multilingual experience.

## Status

The project is under active development.