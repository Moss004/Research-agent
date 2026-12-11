# Research Agent

A command-line research assistant built with LangChain and Google Gemini. You give it a topic, and it searches Wikipedia and DuckDuckGo, then returns a structured summary (topic, summary, sources, tools used) and saves it to a text file.

## Features

- Searches the web (DuckDuckGo) and Wikipedia
- Returns structured output with a summary and sources
- Remembers earlier questions in the same session
- Saves research results to `research_output.txt`

## Requirements

- Python 3.12
- A free Google Gemini API key from [Google AI Studio](https://aistudio.google.com)

## Usage

```
python main.py
```

Type a topic when prompted, for example `history of the Eiffel Tower`. Type `quit` to exit.

## Project structure

- `main.py`: creates the model and agent, runs the chat loop
- `tools.py`: search, Wikipedia, and save-to-file tools

## Built with

LangChain, LangGraph, Google Gemini, Wikipedia, DuckDuckGo