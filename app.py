import streamlit as st
import os
import sys
import uuid
from datetime import datetime
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))
from models.llm import get_chatgroq_model, get_concise_model, get_detailed_model, invoke_messages_with_fallback
from utils.rag_utils import get_rag_system
from utils.web_search_utils import get_web_search_tool
from utils.file_processor import get_file_processor
from config.config import is_serper_configured, CONCISE_MAX_TOKENS, DETAILED_MAX_TOKENS


# Custom CSS for modern ChatGPT-like design
def load_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Dark Theme */
    .stApp {
        background-color: #212121;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
    .stActionButton {display: none;}
    header {visibility: hidden;}
    
    /* Main content area */
    .main .block-container {
        padding: 0;
        max-width: none;
        background-color: #212121;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #171717;
        border-right: 1px solid #2d2d2d;
        width: 280px;
        padding: 0;
    }
    
    .sidebar .sidebar-content {
        background-color: #171717;
        padding: 1rem;
    }
    
    /* New Chat Button */
    .new-chat-container {
        margin-bottom: 2rem;
    }
    
    .stButton > button {
        background-color: transparent !important;
        color: #ffffff !important;
        border: 1px solid #4a4a4a !important;
        border-radius: 8px !important;
        padding: 0.75rem 1rem !important;
        font-weight: 500 !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 0.5rem !important;
        font-size: 0.9rem !important;
    }
    
    .stButton > button:hover {
        background-color: #2a2a2a !important;
        border-color: #6a6a6a !important;
    }
    
    /* Chat History */
    .chat-history-section {
        margin-bottom: 2rem;
    }
    
    .chat-history-title {
        color: #8e8e8e;
        font-size: 0.8rem;
        font-weight: 500;
        margin-bottom: 0.75rem;
        padding-left: 0.5rem;
    }
    
    .chat-item-btn {
        background-color: transparent !important;
        color: #d0d0d0 !important;
        border: none !important;
        border-radius: 6px !important;
        padding: 0.6rem 0.75rem !important;
        font-weight: 400 !important;
        width: 100% !important;
        text-align: left !important;
        font-size: 0.85rem !important;
        margin: 0.1rem 0 !important;
        transition: all 0.15s ease !important;
    }
    
    .chat-item-btn:hover {
        background-color: #2a2a2a !important;
        color: #ffffff !important;
    }
    
    /* Controls Section */
    .controls-section {
        background-color: #1a1a1a;
        border-radius: 8px;
        padding: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .control-row {
        display: flex;
        gap: 0.5rem;
        margin-bottom: 1rem;
    }
    
    .control-row:last-child {
        margin-bottom: 0;
    }
    
    .control-btn {
        flex: 1;
        background-color: #2d2d2d !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 6px !important;
        padding: 0.5rem !important;
        font-size: 0.8rem !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
    }
    
    .control-btn:hover {
        background-color: #3a3a3a !important;
    }
    
    .control-btn.primary {
        background-color: #10a37f !important;
    }
    
    .control-btn.primary:hover {
        background-color: #0d8f6c !important;
    }
    
    .control-btn.danger {
        background-color: #dc3545 !important;
    }
    
    .control-btn.danger:hover {
        background-color: #c82333 !important;
    }
    
    /* Response Mode Selector */
    .stSelectbox > div > div {
        background-color: #2d2d2d !important;
        border: 1px solid #4a4a4a !important;
        color: #ffffff !important;
        border-radius: 6px !important;
        font-size: 0.85rem !important;
    }
    
    /* File Upload */
    .stFileUploader {
        background-color: #2d2d2d !important;
        border: 1px dashed #4a4a4a !important;
        border-radius: 6px !important;
        padding: 0.75rem !important;
    }
    
    .stFileUploader label {
        color: #d0d0d0 !important;
        font-size: 0.8rem !important;
    }
    
    /* Status indicators */
    .status-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.8rem;
        margin-top: 1rem;
    }
    
    .status-card {
        background: linear-gradient(135deg, #1f1f1f 0%, #1a1a1a 100%);
        border-radius: 8px;
        padding: 0.75rem;
        text-align: center;
        border: 1px solid #2a2a2a;
        transition: all 0.3s ease;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    .status-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        border-color: #3a3a3a;
    }
    
    .status-value {
        font-size: 1.2rem;
        font-weight: 600;
        color: #10a37f;
    }
    
    .status-label {
        font-size: 0.7rem;
        color: #8e8e8e;
        margin-top: 0.25rem;
    }
    
    /* Main chat area */
    .chat-main {
        background-color: #212121;
        min-height: 100vh;
        display: flex;
        flex-direction: column;
    }
    
    /* Welcome screen */
    .welcome-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        min-height: 70vh;
        text-align: center;
        max-width: 800px;
        margin: 0 auto;
        padding: 2rem;
    }
    
    .welcome-title {
        font-size: 2.5rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 1rem;
        letter-spacing: -0.5px;
    }
    
    .welcome-subtitle {
        font-size: 1rem;
        color: #8e8e8e;
        margin-bottom: 2rem;
    }
    
    /* Chat messages */
    .stChatMessage {
        background: transparent !important;
        border: none !important;
        padding: 1.5rem 2rem !important;
        max-width: 800px !important;
        margin: 0 auto !important;
    }
    
    .stChatMessage[data-testid*="user"] .stChatMessageContent {
        background-color: #343541 !important;
        color: #ffffff !important;
        padding: 1rem 1.5rem !important;
        border-radius: 1rem !important;
        margin-left: auto !important;
        max-width: 80% !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2) !important;
    }
    
    .stChatMessage[data-testid*="assistant"] .stChatMessageContent {
        background-color: transparent !important;
        color: #ffffff !important;
        padding: 1rem 0 !important;
    }
    
    /* Chat input */
    .stChatInput {
        background-color: #212121 !important;
        border-top: 1px solid #2d2d2d !important;
        padding: 1.5rem 2rem !important;
        position: sticky;
        bottom: 0;
    }
    
    .stChatInput > div {
        max-width: 800px !important;
        margin: 0 auto !important;
    }
    
    .stChatInput input {
        background-color: #40414f !important;
        border: 1px solid #565869 !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        padding: 12px 45px 12px 16px !important;
        font-size: 1rem !important;
        width: 100% !important;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1) !important;
    }
    
    .stChatInput input:focus {
        border-color: #10a37f !important;
        outline: none !important;
        box-shadow: 0 0 0 2px rgba(16, 163, 127, 0.2) !important;
    }
    
    .stChatInput input::placeholder {
        color: #8e8e8e !important;
    }
    
    /* Success/Error messages */
    .stSuccess {
        background-color: #10a37f !important;
        color: white !important;
        border: none !important;
        border-radius: 6px !important;
        font-size: 0.8rem !important;
    }
    
    .stError {
        background-color: #dc3545 !important;
        color: white !important;
        border: none !important;
        border-radius: 6px !important;
        font-size: 0.8rem !important;
    }
    </style>
    """, unsafe_allow_html=True)


def get_chat_response(response_mode, messages, system_prompt, context="", web_results=""):
    try:
        enhanced_prompt = system_prompt
        if context:
            enhanced_prompt += f"\n\nRelevant document context:\n{context}"
        if web_results:
            enhanced_prompt += f"\n\nWeb search results:\n{web_results}"
        
        formatted_messages = [SystemMessage(content=enhanced_prompt)]
        
        for msg in messages:
            if msg["role"] == "user":
                formatted_messages.append(HumanMessage(content=msg["content"]))
            else:
                formatted_messages.append(AIMessage(content=msg["content"]))
        
        max_tokens = CONCISE_MAX_TOKENS if response_mode == "Concise" else DETAILED_MAX_TOKENS
        response_text = invoke_messages_with_fallback(formatted_messages, max_tokens=max_tokens)
        return response_text
    
    except Exception as e:
        return f"Error getting response: {str(e)}"


def initialize_session_state():
    if "chats" not in st.session_state:
        st.session_state.chats = {}
    if "current_chat_id" not in st.session_state:
        st.session_state.current_chat_id = None
    if "messages" not in st.session_state:
        st.session_state.messages = []


def create_new_chat():
    chat_id = str(uuid.uuid4())
    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": [],
        "created_at": datetime.now()
    }
    st.session_state.current_chat_id = chat_id
    st.session_state.messages = []
    st.rerun()


def switch_chat(chat_id):
    if chat_id in st.session_state.chats:
        st.session_state.current_chat_id = chat_id
        st.session_state.messages = st.session_state.chats[chat_id]["messages"]
        st.rerun()


def update_chat_title(chat_id, first_message):
    if chat_id in st.session_state.chats:
        title = first_message[:25] + "..." if len(first_message) > 25 else first_message
        st.session_state.chats[chat_id]["title"] = title


def save_current_chat():
    if st.session_state.current_chat_id and st.session_state.current_chat_id in st.session_state.chats:
        st.session_state.chats[st.session_state.current_chat_id]["messages"] = st.session_state.messages


def main():
    st.set_page_config(
        page_title="ChatBot",
        page_icon="💬",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    load_custom_css()
    initialize_session_state()
    
    # Initialize systems
    rag_system = get_rag_system()
    web_search = get_web_search_tool()
    file_processor = get_file_processor()
    
    # Sidebar
    with st.sidebar:
        # New Chat Button
        st.markdown('<div class="new-chat-container">', unsafe_allow_html=True)
        if st.button("✨ New chat", key="new_chat_btn", use_container_width=True):
            create_new_chat()
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Chat History
        if st.session_state.chats:
            st.markdown('<div class="chat-history-section">', unsafe_allow_html=True)
            st.markdown('<div class="chat-history-title">Recent</div>', unsafe_allow_html=True)
            
            for chat_id, chat_data in reversed(list(st.session_state.chats.items())):
                is_active = chat_id == st.session_state.current_chat_id
                if st.button(
                    chat_data["title"], 
                    key=f"chat_{chat_id}",
                    use_container_width=True,
                    type="primary" if is_active else "secondary"
                ):
                    switch_chat(chat_id)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Controls Section
        st.markdown('<div class="controls-section">', unsafe_allow_html=True)
        
        # Response Mode
        response_mode = st.selectbox(
            "Response Mode",
            ["Detailed", "Concise"],
            index=0,
            key="response_mode"
        )
        
        # File Upload
        uploaded_file = st.file_uploader(
            "Upload Document",
            type=['txt', 'pdf', 'docx', 'md'],
            key="file_uploader"
        )
        
        if uploaded_file is not None:
            try:
                with st.spinner("Processing..."):
                    file_content = uploaded_file.read()
                    is_valid, message = file_processor.is_valid_file(uploaded_file.name, len(file_content))
                    
                    if is_valid:
                        text = file_processor.process_file(uploaded_file.name, file_content)
                        rag_system.add_document(text, uploaded_file.name)
                        rag_system.save_vector_store()
                        st.success(f"✅ {uploaded_file.name} uploaded!")
                    else:
                        st.error(f"❌ {message}")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
        
        # Action Buttons
        st.markdown('<div class="control-row">', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Clear Chat", key="clear_chat", use_container_width=True):
                if st.session_state.current_chat_id:
                    st.session_state.messages = []
                    st.session_state.chats[st.session_state.current_chat_id]["messages"] = []
                    st.rerun()
        
        with col2:
            if st.button("Clear Docs", key="clear_docs", use_container_width=True):
                rag_system.chunks = []
                rag_system.embeddings = []
                rag_system.save_vector_store()
                st.success("Cleared!")
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Status
        doc_count = len(rag_system.chunks) if hasattr(rag_system, 'chunks') else 0
        web_status = "✓" if is_serper_configured() else "✗"
        
        st.markdown(f"""
        <div class="status-grid">
            <div class="status-card">
                <div class="status-value">{doc_count}</div>
                <div class="status-label">Documents</div>
            </div>
            <div class="status-card">
                <div class="status-value">{web_status}</div>
                <div class="status-label">Web Search</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Main Chat Area
    st.markdown('<div class="chat-main">', unsafe_allow_html=True)
    
    # System prompt
    system_prompt = f"""You are a helpful AI assistant. Answer questions clearly and accurately.
    Response mode: {response_mode}
    {f'Keep responses concise and to the point (max 2-3 sentences).' if response_mode == 'Concise' else 'Provide detailed and comprehensive responses.'}
    If you have document context or web search results, use them to enhance your response."""
    
    # Display messages or welcome screen
    if st.session_state.messages:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    else:
        # Welcome Screen
        st.markdown("""
        <div class="welcome-container">
            <h1 class="welcome-title">What can I help with?</h1>
            <p class="welcome-subtitle">Ask me anything - I can search the web, analyze documents, and provide detailed responses.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Chat Input
    if prompt := st.chat_input("Message ChatBot..."):
        # Create new chat if none exists
        if not st.session_state.current_chat_id:
            create_new_chat()
            update_chat_title(st.session_state.current_chat_id, prompt)
        
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        save_current_chat()
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                context = ""
                web_results = ""
                
                # RAG retrieval
                relevant_chunks = rag_system.retrieve_relevant_chunks(prompt)
                if relevant_chunks:
                    context_parts = []
                    for chunk in relevant_chunks:
                        context_parts.append(f"[{chunk['filename']}] {chunk['text'][:300]}...")
                    context = "\n\n".join(context_parts)
                
                # Web search
                if is_serper_configured() and web_search.should_search(prompt):
                    search_results = web_search.search(prompt)
                    if search_results:
                        web_parts = []
                        for result in search_results:
                            web_parts.append(f"**{result['title']}**: {result['snippet']}")
                        web_results = "\n\n".join(web_parts)
                
                # Get response
                response = get_chat_response(
                    response_mode,
                    st.session_state.messages,
                    system_prompt,
                    context,
                    web_results
                )
                st.markdown(response)
        
        # Add assistant message and save
        st.session_state.messages.append({"role": "assistant", "content": response})
        save_current_chat()
        st.rerun()


if __name__ == "__main__":
    main()