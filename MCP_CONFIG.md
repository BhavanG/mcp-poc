# MCP Server Configuration Example

This file shows how to configure the Weather MCP Server with various MCP clients.

## For Claude Desktop (Claude.app)

Edit your Claude Desktop configuration file:

**On Windows:**
`%APPDATA%\Claude\claude_desktop_config.json`

**On macOS:**
`~/Library/Application Support/Claude/claude_desktop_config.json`

Add this to the `mcpServers` object:

```json
{
  "mcpServers": {
    "weather": {
      "command": "python",
      "args": ["C:\\path\\to\\mcp-poc\\server.py"],
      "env": {
        "PYTHONPATH": "C:\\path\\to\\mcp-poc"
      }
    }
  }
}
```

## For Cline / VSCode

If using Cline extension in VSCode, add to `.cline/mcp-servers.json`:

```json
{
  "mcpServers": {
    "weather": {
      "command": "python",
      "args": ["D:\\MCP-Learning\\mcp-poc\\server.py"]
    }
  }
}
```

## For Node.js MCP Clients

Install the MCP client library:

```bash
npm install @modelcontextprotocol/sdk
```

Then connect to the Python server via stdio:

```javascript
const { spawn } = require('child_process');
const { ClientConnection } = require('@modelcontextprotocol/sdk/client');

const process = spawn('python', ['D:\\MCP-Learning\\mcp-poc\\server.py']);
const client = new ClientConnection(process.stdin, process.stdout);

// Call tools
await client.callTool('get_weather_by_location', { location: 'London' });
```

## Running as HTTP Server

To expose the MCP server as an HTTP endpoint, you can use a wrapper:

```python
from mcp.server.fastmcp import FastMCP
from fastapi import FastAPI
import uvicorn
import subprocess

app = FastAPI()

@app.post("/tools/call")
async def call_tool(request: dict):
    tool_name = request.get("tool")
    params = request.get("params", {})
    # Call MCP tool here
    pass

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

## Environment Variables

You can customize the server behavior with environment variables:

```bash
# Windows PowerShell
$env:MCP_LOG_LEVEL = "debug"
python server.py

# Windows CMD
set MCP_LOG_LEVEL=debug
python server.py

# Linux/macOS
export MCP_LOG_LEVEL=debug
python server.py
```

## Testing the Tools

Once configured, you can ask your AI client:

- "What's the weather in London?"
- "Get weather for Paris"
- "What's the temperature in Tokyo?"
- "Tell me weather conditions for New York"
- "Hello there" (tests the hello tool)

The AI will automatically use the MCP tools to fetch the data and respond to you.

## Troubleshooting

If the tools don't appear in your client:

1. **Check Python Installation**: Ensure Python 3.8+ is installed
   ```bash
   python --version
   ```

2. **Install Requirements**: Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. **Check Path**: Verify the path to server.py is correct in your config

4. **Run in Terminal**: Test the server directly
   ```bash
   python server.py
   ```

5. **Check Logs**: Enable debug logging to see what's happening
   ```bash
   $env:MCP_DEBUG = "1"
   python server.py
   ```

## Architecture

```
Client (Claude, Cline, etc.)
    ↓
MCP Protocol (stdio/HTTP)
    ↓
MCP Server (FastMCP)
    ↓
Tools
    ├── hello
    ├── get_weather (by coordinates)
    └── get_weather_by_location
    ↓
External APIs
    ├── Open-Meteo Weather API
    └── Open-Meteo Geocoding API
```
