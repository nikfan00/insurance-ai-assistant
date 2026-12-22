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
| GET | `/` | Serves the