"""LangSmith tracing integration for the code reviewer."""

from __future__ import annotations

import os
from contextlib import contextmanager
from pathlib import Path
from typing import Generator

from dotenv import load_dotenv
import streamlit as st

PROJECT_DOTENV = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=PROJECT_DOTENV, override=False)


def setup_langsmith() -> bool:
    """
    Initialize LangSmith configuration from environment or Streamlit secrets.
    
    Returns True if LangSmith is properly configured, False otherwise.
    """
    try:
        # Try to get API key from Streamlit secrets first, then environment
        api_key = st.secrets.get("LANGSMITH_API_KEY") or os.getenv("LANGSMITH_API_KEY")
        project = st.secrets.get("LANGSMITH_PROJECT") or os.getenv("LANGSMITH_PROJECT", "code-reviewer")
        
        if not api_key:
            return False
        
        os.environ["LANGSMITH_API_KEY"] = api_key
        os.environ["LANGSMITH_PROJECT"] = project
        os.environ["LANGSMITH_TRACING"] = "true"
        os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
        
        return True
    except Exception:
        return False


def is_langsmith_enabled():
    return False

@contextmanager
def trace_code_review(code_snippet: str, language: str) -> Generator[None, None, None]:
    """
    Context manager for tracing a code review operation with LangSmith.
    
    Usage:
        with trace_code_review(code, language):
            response = client.chat.completions.create(...)
    """
    try:
        from langsmith import trace
        
        # Create a trace context for this code review
        with trace(
            name="code_review",
            inputs={
                "language": language,
                "code_length": len(code_snippet),
                "code_preview": code_snippet[:100] + ("..." if len(code_snippet) > 100 else ""),
            },
        ) as run:
            run.metadata = {
                "app": "automated_code_reviewer",
                "language": language,
            }
            yield
    except (ImportError, Exception):
        # If LangSmith is not available or fails, continue without tracing
        yield


def get_langsmith_status() -> dict:
    """Return the current LangSmith configuration status."""
    enabled = is_langsmith_enabled()
    project = os.getenv("LANGSMITH_PROJECT", "Not configured")
    
    return {
        "enabled": enabled,
        "project": project if enabled else "N/A",
    }
