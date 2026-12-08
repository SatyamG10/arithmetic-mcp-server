# Arithmetic MCP Server

A simple Model Context Protocol (MCP) server that exposes basic arithmetic
operations as tools to MCP-compatible clients (Claude Desktop, Cursor, etc.).

## Features
Exposes five arithmetic tools, each accepting numbers or numeric strings:
- `add` — add two numbers
- `subtract` — subtract two numbers
- `multiply` — multiply two numbers
- `divide` — divide two numbers
- `modulus` — remainder of a division

## Tech stack
Python · FastMCP

## Prerequisites
- Python 3.10+
- An MCP-compatible client (e.g. Claude Desktop, Cursor)

## Installation
```bash
git clone https://github.com/SatyamG10/arithmetic-mcp-server.git
cd arithmetic-mcp-server
pip install -r requirements.txt
```

## Running
```bash
python main.py
```

## Connect to Claude Desktop
Add this to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "arithmetic": {
      "command": "python",
      "args": ["/absolute/path/to/arithmetic-mcp-server/main.py"]
    }
  }
}
```
Restart Claude Desktop, and the arithmetic tools will be available in your chat.

## Available tools
| Tool | Description |
|------|-------------|
| `add` | Returns `a + b` |
| `subtract` | Returns `a - b` |
| `multiply` | Returns `a * b` |
| `divide` | Returns `a / b` |
| `modulus` | Returns `a % b` (remainder) |
