# BudgetBoss

BudgetBoss is an AI-powered budgeting agent for freelancers and small business owners. It helps users track income and expenses, estimate taxes, view net profit, and receive intelligent financial suggestions through natural language interactions.

## Features

- Track income and expenses
- Estimate taxes
- View net profit
- Receive financial suggestions
- Markdown-based context engineering

## Tech Stack

- FastAPI
- OpenAI GPT-4o
- Pydantic
- python-dotenv

## Setup

1. Clone the repository
2. Create a virtual environment and activate it:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Add your OpenAI API key to a `.env` file:
   ```env
   OPENAI_API_KEY=your-key-here
   ```
5. Run the API server:
   ```bash
   uvicorn app.main:app --reload
   ```

## File Structure

- `app/` - Backend code
- `context/` - Markdown context files
- `tests/` - Unit tests

## License

MIT
