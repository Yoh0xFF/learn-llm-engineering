import gradio as chat


def greet(name: str) -> str:
    return f"Hello, {name}"


def main() -> None:
    chat.Interface(greet, "text", "text").launch()
