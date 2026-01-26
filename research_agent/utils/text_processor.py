def clean_text(text: str) -> str:
    """Basic text cleaning to remove excess whitespace and noise."""
    if not text:
        return ""
    # Replace multiple newlines with single
    text = '\n'.join(line.strip() for line in text.splitlines() if line.strip())
    return text

def chunk_text(text: str, chunk_size: int = 4000) -> list[str]:
    """Split text into chunks for LLM processing."""
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
