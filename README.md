# AI-Powered Insurance Claims Assistant

An AI-powered web application that demonstrates automated insurance claim management using Google Gemini, MCP, FastAPI, and SQLite.

## Overview

The Insurance AI Assistant is a demonstration project designed to simplify insurance claim processing.

Users can interact with an AI agent through a web-based chat interface. The agent understands natural language requests, selects appropriate tools, retrieves claim information, creates claims, and updates claim statuses.

## Features

- **AI-powered interaction:** Communicate with the assistant using natural language.
- **Claim creation:** Create insurance claims through MCP tools.
- **Claim management:** Retrieve claim details and check existing statuses.
- **Status updates:** Approve or reject claims and return them to review.
- **Data persistence:** Store and retrieve claim information using SQLite.
- **Input validation:** Reject invalid requests and unsupported status values.
- **Web interface:** Interact with the agent through a browser-based chat.

## Architecture

The application consists of the following components:

| Component | Responsibility |
|---|---|
| Frontend (HTML, CSS, JavaScript) | User interface and HTTP requests |
| FastAPI | Backend and API endpoints |
| Google Gemini | Natural language understanding and tool selection |
| MCP | Communication between the AI model and available tools |
| Python | Business logic and tool execution |
| SQLite | Persistent claim storage |

### Request Flow

1. The user submits a message through the web interface.
2. JavaScript sends the message to FastAPI.
3. FastAPI passes it to the AI agent.
4. Gemini interprets the request and selects an appropriate MCP tool when needed.
5. The MCP server executes the corresponding Python function.
6. SQLite retrieves or updates claim data.
7. The result is returned to the user through the web interface.

## Technology Stack

- Python
- FastAPI
- Google Gemini API
- Model Context Protocol (MCP)
- SQLite
- HTML
- CSS
- JavaScript
- Pydantic

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the web application |
| POST | `/agent` | Sends messages to the AI agent |
| POST | `/claims` | Analyzes insurance claim descriptions |

API documentation is available through Swagger UI at `/docs`.

## Example Use Cases

**Retrieve claim information**

```text
Check the status and details of claim CLAIM-004.
```

**Update a claim**

```text
Approve insurance claim CLAIM-004.
```

**Create a claim**

```text
Create a new insurance claim for a customer whose car was damaged in an accident.
```

## Running the Application

### 1. Clone the repository

```bash
git clone https://github.com/nikfan00/insurance-ai-assistant.git
cd insurance-ai-assistant
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using the provided template:

```bash
cp .env.example .env
```

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Start the application

```bash
uvicorn api:app --reload
```

### 6. Open the application

- **Web interface:** http://127.0.0.1:8000/
- **API documentation:** http://127.0.0.1:8000/docs

## Project Status

**Working demonstration prototype.**

This project demonstrates AI agent integration, MCP-based tool execution, REST API development, input validation, and persistent database operations.

It is intended for demonstration and further development, not yet for production insurance operations.

## Future Improvements

- User authentication and access control.
- Improved error handling and monitoring.
- Audit logs for claim status changes.
- Automated testing.
- Production deployment and security improvements.