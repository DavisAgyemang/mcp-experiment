"""Build the LLM prompt after a file-reading tool returns the README text."""


def summary_prompt(readme_text: str) -> str:
    return f"Summarize the following README in one paragraph:\n\n{readme_text}"
