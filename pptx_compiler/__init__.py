"""PPTX compiler package (MVP)."""
from .compiler import compile_document, CompileError

__all__ = ["compile_document", "CompileError"]
