# 🍳 RecipeMate AI – AI-Powered Recipe & Cooking Guide

An AI-powered Recipe and Cooking Guide Assistant built using **Retrieval-Augmented Generation (RAG)**. It helps users explore recipes, understand cooking instructions, and get general cooking guidance through an interactive web application.

## 🌐 Live Demo

[**Try RecipeMate AI**](https://recipesmate-ai-xprtml7eumgjb6umsdmjvk.streamlit.app/)

## ✨ Features

- **AI Recipe Generation:** Generate recipes based on dish names and serving sizes.
- **PDF & TXT Upload:** Upload your own recipe documents.
- **RAG-Based Question Answering:** Ask questions based on uploaded recipe documents.
- **Ingredient Information:** Get details about ingredients and quantities from uploaded recipes.
- **General Cooking Guidance:** Receive additional cooking suggestions clearly separated from uploaded recipe information.
- **Interactive Interface:** Simple and user-friendly Streamlit application.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- ChromaDB
- Sentence Transformers
- Retrieval-Augmented Generation (RAG)
- PyPDF

## ⚙️ How It Works

1. Upload recipe documents in PDF or TXT format.
2. The application extracts and processes the document content.
3. Recipe text is divided into smaller chunks.
4. Sentence Transformers generate embeddings.
5. ChromaDB stores the processed recipe information.
6. When a user asks a question, relevant recipe chunks are retrieved.
7. Gemini generates an answer using the retrieved context and provides separately labelled general cooking guidance when appropriate.

## 🚀 Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/aishwaryasharavana10/RecipesMate-AI.git
   ```

2. Navigate to the project folder:

   ```bash
   cd RecipesMate-AI
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure your Gemini API key using Streamlit secrets or a local `.env` file.

5. Run the application:

   ```bash
   streamlit run app.py
   ```

## 🔮 Future Enhancements

- Voice-based recipe assistance
- Multilingual cooking support
- Personalized recipe recommendations
- Improved recipe search and filtering

## 👩‍💻 Author

**Aishwarya Saravanan**

B.Tech – Information Technology

---

⭐ If you find this project useful, feel free to explore the live application!

## 📸 Project Screenshots
### 🏠 Home Page
![Home Page](screenshots/home.png)

### 🍲 Recipe Generation
![Recipe Generation](screenshots/recipe-generation.png)

### 💬 AI Chat Interface
![AI Chat](screenshots/chat-interface.png)
