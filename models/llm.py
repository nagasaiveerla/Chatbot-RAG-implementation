import os
import sys
import time
from typing import Optional, List
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from config.config import (
	LLM_PROVIDER,
	# Groq
	GROQ_API_KEY, GROQ_MODEL, GROQ_FALLBACK_MODELS,
	# Gemini
	GEMINI_API_KEY, GEMINI_MODEL_CONCISE, GEMINI_MODEL_DETAILED,
	# Token limits
	CONCISE_MAX_TOKENS, DETAILED_MAX_TOKENS,
)

# Lazy imports for providers
_groq_imported = False
_gemini_imported = False


def _ensure_groq_imports():
	global _groq_imported
	if not _groq_imported:
		from langchain_groq import ChatGroq  # type: ignore
		globals()["ChatGroq"] = ChatGroq
		_groq_imported = True


def _ensure_gemini_imports():
	global _gemini_imported
	if not _gemini_imported:
		from langchain_google_genai import ChatGoogleGenerativeAI  # type: ignore
		globals()["ChatGoogleGenerativeAI"] = ChatGoogleGenerativeAI
		_gemini_imported = True


# ---------------- Groq helpers (optional) ----------------

def _init_groq(model_name: str, max_tokens: int | None = None):
	_ensure_groq_imports()
	return globals()["ChatGroq"](
		api_key=GROQ_API_KEY,
		model=model_name,
		**({"max_tokens": max_tokens} if max_tokens is not None else {})
	)


def _candidate_groq_models() -> List[str]:
	return [GROQ_MODEL] + list(GROQ_FALLBACK_MODELS)


def _is_model_error(err: Exception) -> bool:
	msg = str(err).lower()
	return ("model" in msg and ("decommissioned" in msg or "not found" in msg or "does not exist" in msg)) or ("model_not_found" in msg)


def _init_groq_with_fallbacks(max_tokens: int | None = None):
	last_error = None
	for candidate in _candidate_groq_models():
		try:
			return _init_groq(candidate, max_tokens=max_tokens)
		except Exception as e:
			last_error = e
			if not _is_model_error(e):
				break
	if last_error is not None:
		raise RuntimeError(f"Failed to initialize Groq model. Last error: {str(last_error)}")
	raise RuntimeError("Failed to initialize Groq model due to unknown error.")


# ---------------- Gemini helpers (primary) ----------------

def _init_gemini(model_name: str, max_tokens: int | None = None):
	_ensure_gemini_imports()
	return globals()["ChatGoogleGenerativeAI"](
		api_key=GEMINI_API_KEY,
		model=model_name,
		**({"max_output_tokens": max_tokens} if max_tokens is not None else {})
	)


def _is_rate_limit_error(err: Exception) -> bool:
	msg = str(err).lower()
	return "429" in msg or "rate limit" in msg or "too many requests" in msg or "quota" in msg


# ---------------- Public helpers ----------------

def invoke_messages_with_fallback(formatted_messages: list, max_tokens: Optional[int] = None) -> str:
	if LLM_PROVIDER == "gemini":
		# Try detailed first when tokens are large, fallback to flash on rate limit
		primary = GEMINI_MODEL_CONCISE if (max_tokens is not None and max_tokens <= CONCISE_MAX_TOKENS) else GEMINI_MODEL_DETAILED
		fallback = GEMINI_MODEL_CONCISE
		for attempt in range(4):
			model_name = primary if attempt == 0 else fallback
			try:
				model = _init_gemini(model_name, max_tokens=max_tokens)
				response = model.invoke(formatted_messages)
				return response.content
			except Exception as e:
				if _is_rate_limit_error(e) and attempt < 3:
					# exponential backoff: 1s, 2s, 4s
					time.sleep(2 ** attempt)
					continue
				raise RuntimeError(f"Gemini error: {str(e)}")
	# Groq fallback path if configured
	model = _init_groq_with_fallbacks(max_tokens=max_tokens)
	response = model.invoke(formatted_messages)
	return response.content


def get_chatgroq_model():
	return _init_groq_with_fallbacks()


def get_concise_model():
	if LLM_PROVIDER == "gemini":
		return _init_gemini(GEMINI_MODEL_CONCISE, max_tokens=CONCISE_MAX_TOKENS)
	return _init_groq_with_fallbacks(max_tokens=CONCISE_MAX_TOKENS)


def get_detailed_model():
	if LLM_PROVIDER == "gemini":
		return _init_gemini(GEMINI_MODEL_DETAILED, max_tokens=DETAILED_MAX_TOKENS)
	return _init_groq_with_fallbacks(max_tokens=DETAILED_MAX_TOKENS)