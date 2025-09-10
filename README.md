# 🤖 Enhanced ChatBot

<div align="center">
  

**A modern, feature-rich AI chatbot with document analysis, web search, and ChatGPT-inspired UI**

[🚀 Quick Start](#-quick-start) • [✨ Features](#-features) • [📖 Documentation](#-documentation) • [🔧 Configuration](#-configuration)

</div>

---

## 📋 Table of Contents

- [✨ Features](#-features)
- [🎯 Demo](#-demo)
- [🚀 Quick Start](#-quick-start)
- [🔧 Installation](#-installation)
- [⚙️ Configuration](#️-configuration)
- [🎨 UI Features](#-ui-features)
- [📚 Usage](#-usage)
- [🔌 API Integration](#-api-integration)
- [📁 Project Structure](#-project-structure)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Features

### 🧠 **Core AI Capabilities**
- **Multiple Response Modes**: Choose between Detailed and Concise responses
- **Document Analysis**: Upload and analyze PDF, DOCX, TXT, and Markdown files
- **Web Search Integration**: Real-time web search with Serper API
- **RAG System**: Retrieval-Augmented Generation for document-based Q&A
- **Multi-Model Support**: Integration with various LLM providers

### 🎨 **Modern UI/UX**
- **ChatGPT-Inspired Design**: Clean, modern interface with dark theme
- **Floating Sidebar**: Interactive sidebar with hover animations
- **Chat History**: Persistent chat sessions with easy navigation
- **Real-time Status**: Live indicators for document count and web search status
- **Responsive Design**: Optimized for desktop and mobile devices

### 🔧 **Advanced Features**
- **Session Management**: Multiple chat sessions with automatic saving
- **File Processing**: Intelligent document parsing and chunking
- **Vector Storage**: Efficient document embedding and retrieval
- **Error Handling**: Robust fallback systems and error management

---

## 🎯 Demo

### 🖼️ **Interface Preview**

```
┌─────────────────────────────────────────────────────────────────┐
│  ✨ New chat                    │                               │
│                                  │   What can I help with?       │
│  Recent                          │                               │
│  • How to setup Python env...  c │   Ask me anything - I can     │
│  • Document analysis help        │   search the web, analyze     │
│                                  │   documents, and provide      │
│  Response Mode: [Detailed ▼]     │   detailed responses.         │
│                                  │                               │
│  📄 Upload Document              │                               │
│  [Drag and drop file here]       │                               │
│                                  │                               │
│  [Clear Chat] [Clear Docs]       │                               │
│                                  │                               │
│  📊 Status                       │                               │
│  Documents: 3    Web Search:     │  [Message ChatBot...]         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Git

### One-Command Setup

```bash
# Clone and setup in one go
git clone https://github.com/yourusername/enhanced-chatbot.git && cd enhanced-chatbot && pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

🎉 **That's it!** Your chatbot will be available at `http://localhost:8501`

---




## 📁 Project Structure

```
enhanced-chatbot/
├── 📄 app.py                    # Main Streamlit application
├── 📁 models/
│   └── 🧠 llm.py               # LLM model configurations
├── 📁 utils/
│   ├── 🔍 web_search_utils.py  # Web search functionality
│   ├── 📊 rag_utils.py         # RAG system implementation
│   └── 📄 file_processor.py    # Document processing
├── 📁 config/
│   └── ⚙️ config.py            # Configuration settings
├── 📁 data/
│   ├── 💾 vector_store/        # Persistent vector storage
│   └── 📚 uploaded_docs/       # Temporary document storage
├── 🎨 requirements.txt          # Python dependencies
├── 🔧 .env.example             # Environment template
├── 📖 README.md                # This file
└── 📜 LICENSE                  # MIT License
```



### 💡 **Ideas Welcome**
Have a feature idea? [Create an issue](../../issues/new) with the `enhancement` label!

---



---

## 📄 License

```
MIT License

Copyright (c) 2024 Enhanced ChatBot

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## 🙏 Acknowledgments

- **Streamlit** - For the amazing web app framework
- **LangChain** - For the powerful LLM orchestration
- **OpenAI** - For setting the standard in conversational AI
- **Groq** - For lightning-fast inference
- **Contributors** - For making this project better

---

<div align="center">

### 🌟 **Star this repo if you found it helpful!** 🌟

**Made with ❤️ and lots of ☕**

[⬆️ Back to Top](#-enhanced-chatbot)

</div>