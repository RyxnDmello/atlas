def assemble(prompt: str, context_chunks: list[str]) -> str:
    """Preserve the exact ordered Unicode input shared by counting and Interactions."""
    return "\n\n".join([*context_chunks, prompt])
