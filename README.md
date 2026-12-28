# AI Tool-Using Agent

An intelligent AI assistant built using Python, LangChain, Google Gemini, and Streamlit.

## Features

- AI-powered conversations using Google Gemini.
- Automatic tool selection using LangChain.
- Calculator tool for mathematical calculations.
- Web search tool for current information.
- Multi-step tool execution.
- Visible tool execution logs.
- Error handling.
- Interactive Streamlit interface.

## Technologies Used

- Python
- LangChain
- Google Gemini
- DuckDuckGo Search
- Streamlit
- Pytest

## Project Structure

```text
langchain-tool-using-ai-agent/
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── tools.py
│   └── app.py
├── tests/
│   └── test_tools.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/AGNELRENO/langchain-tool-using-ai-agent.git
cd langchain-tool-using-ai-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never upload your actual API key to GitHub.

## Run the Agent

```bash
python -m src.agent
```

## Run Streamlit

```bash
streamlit run src/app.py
```

Open `http://localhost:8501` in your browser.

## Example 1: Calculator

Input:

`Calculate 987654321 * 123456789`

Result:

`121932631112635269`

## Example 2: Multiple Tools

Input:

`Search for the population of Chennai and calculate 5% of the population you find.`

The agent used web_search to retrieve a population estimate and calculator to calculate 5%.

Population used: 11,150,000

Calculation: 11,150,000 × 0.05

Result: 557,500

*This example uses the search result obtained during testing, not a confirmed current census count.*

## Testing

```bash
python -m pytest tests/ -v
```

## Author

**Agnel Reno**

GitHub: https://github.com/AGNELRENO

## Repository

https://github.com/AGNELRENO/langchain-tool-using-ai-agent
