def to_markdown(title: str, bullets: list[str]) -> str:
    return "\n".join([f"### {title}", ""] + [f"- {b}" for b in bullets])
