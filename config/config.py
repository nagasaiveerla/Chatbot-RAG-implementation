import os
from dotenv import load_dotenv

load_dotenv()

# ---------------- Safe placeholders (committed to Git) ----------------
DEFAULT_GROQ_API_KEY = "YOUR_GROQ_API_KEY_HERE"
DEFAULT_GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
DEFAULT_SERPER_API_KEY = "YOUR_SERPER_API_KEY_HERE"

# ---------------- API Keys (env wins, else placeholder) ----------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY", DEFAULT_GROQ_API_KEY)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", DEFAULT_GEMINI_API_KEY)
SERPER_API_KEY = os.getenv("SERPER_API_KEY", DEFAULT_SERPER_API_KEY)

# Provider selection: 'gemini' or 'groq'
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")

# Groq configs (kept for optional fallback)
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama3-70b-8192")
GROQ_FALLBACK_MODELS = [
	"llama-3.2-11b-text",
	"llama3-70b-8192",
	"llama3-8b-8192",
	"mixtral-8x7b-32768",
]

# Gemini configs
GEMINI_MODEL_CONCISE = os.getenv("GEMINI_MODEL_CONCISE", "gemini-1.5-flash")
GEMINI_MODEL_DETAILED = os.getenv("GEMINI_MODEL_DETAILED", "gemini-1.5-pro")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
MAX_CHUNKS = 5

CONCISE_MAX_TOKENS = 150
DETAILED_MAX_TOKENS = 1000

ALLOWED_EXTENSIONS = ['.txt', '.pdf', '.docx', '.md']
MAX_FILE_SIZE = 10 * 1024 * 1024

VECTOR_STORE_PATH = "vector_store"


def _is_placeholder(value: str) -> bool:
	return isinstance(value, str) and value.startswith("YOUR_") and value.endswith("_HERE")


def is_groq_configured() -> bool:
	return isinstance(GROQ_API_KEY, str) and not _is_placeholder(GROQ_API_KEY) and len(GROQ_API_KEY) > 10


def is_serper_configured() -> bool:
	return isinstance(SERPER_API_KEY, str) and not _is_placeholder(SERPER_API_KEY) and len(SERPER_API_KEY) > 5


def is_gemini_configured() -> bool:
	return isinstance(GEMINI_API_KEY, str) and not _is_placeholder(GEMINI_API_KEY) and len(GEMINI_API_KEY) > 20