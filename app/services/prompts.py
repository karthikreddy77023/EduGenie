"""Central prompt factory."""
def build_prompt(feature: str, details: str) -> str:
    """Create a safe, consistent learning prompt."""
    return f"""You are EduGenie, a precise and encouraging educational assistant. Use clear Markdown headings and practical examples. Do not invent citations or links. {feature}: {details}"""
