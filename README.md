# mcp-experiment

## Large language models and MCP

A large language model (LLM) generates text by predicting the next token in a sequence. It can summarize a document you include in a prompt, but it cannot open a file on your computer on its own.

The Model Context Protocol (MCP) gives an AI application a standard way to connect to tools and data sources. For example, if an MCP server offers a file-reading tool, the model can request a README by name. The application can then call the tool if permitted and pass the text back to the model to summarize.
