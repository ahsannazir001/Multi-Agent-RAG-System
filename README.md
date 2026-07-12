# Multi-Agent RAG System

An advanced, production-ready AI assistant application featuring multi-agent architectures, Retrieval-Augmented Generation (RAG), and full bilingual (English/Urdu) localization support — powered by Google Gemini.

---

## 🚀 Key Features

* 🤖 **Multi-Agent Architecture**: Custom AI agents designed for specialized tasks including question answering, assessment generation, and context-aware reasoning.
* 🧠 **RAG (Retrieval-Augmented Generation)**: Knowledge-grounded AI responses using a custom document retrieval pipeline for accurate, context-specific answers.
* 🌐 **Bilingual Support (English & Urdu)**: Full i18n (internationalization) implementation supporting Urdu language output, with native text rendering and localization.
* 🔊 **Text-to-Speech (TTS)**: Integrated Text-to-Speech for audio output of AI-generated responses.
* 📊 **Assessment & Quality Engine**: Built-in modules to evaluate and score AI-generated assessments for quality assurance.
* 🔐 **Secure Authentication**: JWT-based authentication system for secure user session management.
* 🌐 **Flask REST API Backend**: Clean, modular RESTful API architecture with structured routing and middleware.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| **Backend Framework** | Python Flask |
| **AI / LLM** | Google Gemini API |
| **Agent Orchestration** | LangChain |
| **RAG Pipeline** | Custom Document Retrieval System |
| **Authentication** | JSON Web Tokens (JWT) |
| **Bilingual RAG** | Bilingual Vector Database (English/Urdu) with RAG-based content retrieval |
| **Text-to-Speech** | Integrated TTS Engine |
| **Frontend** | HTML, CSS, JavaScript (Jinja2 Templates) |
| **Testing** | Pytest |

---

## 📁 Repository Structure

```text
├── backend/
│   ├── analysis_engine.py    # Core analysis module
│   ├── assessment_quality.py # Assessment quality scoring
│   ├── tasks/                # Background task handlers
│   └── utils/                # Shared utility functions
├── frontend/
│   └── templates/            # HTML Jinja2 templates
├── docs/                     # Project documentation
├── scripts/                  # Automation & setup scripts
├── tests/                    # Unit and integration tests
├── run.py                    # Application entry point
└── README.md
```

> [!NOTE]
> **Intellectual Property Protection:** To protect the core intellectual property of this application, proprietary implementation files including AI agent definitions, RAG pipeline code, LLM integration, API routing logic, prompt engineering files, authentication store, and localized datasets have been omitted from this public repository. The architecture, utilities, and project structure are retained to demonstrate software design and AI system integration capabilities.

---

## 🎯 Use Cases

* University campus AI assistant with multi-language support
* Intelligent Q&A system grounded in custom knowledge bases
* Automated assessment generation and quality evaluation
* Bilingual AI applications for Urdu-speaking users
