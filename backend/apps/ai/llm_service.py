"""
LLM Service - Backward compatibility wrapper
This module provides backward compatibility for imports.
New code should import from services.llm_service directly.
"""

from .services.llm_service import LLMService, LLMServiceException

__all__ = ["LLMService", "LLMServiceException"]
