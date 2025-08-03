
# 📚 Guruji - AI Homework Helper

Guruji is an AI-powered homework assistant that helps students complete their schoolwork by using **their own books**. Rather than directly giving answers, Guruji **guides children step-by-step** to discover answers on their own — encouraging understanding and exploration.

---

## 🌟 Features

- 🧠 **GPT-4-Powered Guidance**: Friendly chatbot guides students using content from uploaded books.
- 📄 **PDF Book Upload**: Students can upload their school textbooks in PDF format.
- 🗂️ **Book-Aware Chat**: Students choose a book, then chat with Guruji about its contents.
- 🧭 **Chapter-Level Interaction**: Guruji prompts the student to choose a chapter and starts asking relevant questions.
- 🤔 **Answer Validation**: Students' answers are validated by comparing them with correct answers derived from the book.
- 🔍 **RAG-Based QA**: Uses Retrieval-Augmented Generation (RAG) to extract questions and generate QA pairs.
- 🧠 **Function Calling**: GPT decides whether the student wants guidance or validation and invokes the right logic.
- 🗃️ **ChromaDB Vector Store**: Lightweight local vector database stores the book embeddings and QA pairs.
- 🌐 **FastAPI Backend + HTML Frontend**: Clean separation of backend logic and interactive UI.

---

## 📁 Project Structure

```
ai_teacher_app/
├── backend/
│   ├── main.py                  # FastAPI entrypoint
│   ├── chat.py                  # Chat endpoints and orchestration
│   ├── background_tasks.py      # Asynchronous processing after upload
│   ├── agents/
│   │   ├── guide_agent.py
│   │   ├── validator_agent.py
│   │   ├── qa_generator_agent.py
│   │   └── orchestrator_agent.py
│   ├── utils/
│   │   ├── memory.py
│   │   ├── loader.py
│   │   └── vectorstore.py
├── frontend/
│   ├── index.html               # Main chat UI
│   ├── upload.html              # Upload page
│   ├── styles.css
├── data/
│   └── books/                   # Uploaded PDFs
├── db/
│   └── chroma/                  # Vectorstore persistence
├── .env                         # API keys and secrets
└── requirements.txt
```

---

## 🚀 How It Works

1. **Upload a Book**
   - Students upload their own PDF books.
   - Background process vectorizes and stores content in ChromaDB.
   - QA pairs are auto-generated using GPT and stored for validation.

2. **Select a Book & Start Chat**
   - Guruji greets the student and shows available chapters.
   - Begins asking questions from the book.

3. **Guided Discovery**
   - If a student struggles, Guruji guides using contextual hints from the book (no direct answers!).

4. **Validation**
   - If the student gives an answer, Guruji validates it against stored QA pairs using GPT’s function calling.

---

## 🧠 GPT Integration Overview

| Feature                 | Model Used              | Purpose                                     |
|------------------------|-------------------------|---------------------------------------------|
| Guidance Agent         | gpt-3.5-turbo            | Guide student using book context            |
| Validator Agent        | gpt-4 + Function Calling | Compare student answer to stored answer     |
| QA Generation          | gpt-4                   | Extract questions & generate answers        |
| Orchestration Logic    | gpt-3.5-turbo            | Determine whether to guide or validate      |
| Embedding (ChromaDB)   | text-embedding-ada-002   | Store and retrieve book context & QA pairs  |

---

## ⚙️ Setup Instructions

1. **Clone the repo**
   ```bash
   git clone https://github.com/yourname/guruji-ai-teacher.git
   cd guruji-ai-teacher
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv guruji
   source guruji/bin/activate  # or guruji\Scripts\activate on Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create `.env` file**
   ```env
   OPENAI_API_KEY=your_openai_api_key
   ```

5. **Run the backend**
   ```bash
   cd backend
   uvicorn main:app --reload
   ```

6. **Open the frontend**
   - Use Live Server or any simple HTTP server to open `frontend/index.html`.

---

## 🧪 Technologies Used

- **Python**
- **FastAPI**
- **LangChain**
- **OpenAI API**
- **ChromaDB**
- **HTML/CSS/JS**

---

## 💡 Future Enhancements

- Role-based login for parents/teachers.
- Personalized memory for each student.
- Chapter summaries and progress tracking.
- Voice input/output support for younger learners.

---

## 🛡️ License

This project is for educational and demo purposes. Customize and adapt it as needed.

---

## 🙏 Acknowledgments

- OpenAI for the GPT models
- LangChain & Chroma for vector-powered search
- PyMuPDF for PDF parsing

---
