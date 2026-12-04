from http.client import HTTPConnection

from mcp.server.mcpserver import MCPServer

mcp = MCPServer("juice-shop-header-check")
LAB_HOST = "172.30.0.20"
LAB_PORT = 3000

@mcp.tool()
def check_nosniff(target: str) -> dict:
    """Check only the nosniff response header on the fixed Juice Shop home page."""
    if target != LAB_HOST:
        return {"result": "refused", "reason": "Target is outside the allowlist."}

    connection = HTTPConnection(LAB_HOST, LAB_PORT, timeout=5)
    try:
        connection.request("GET", "/")
        response = connection.getresponse()
        values = [
            value for name, value in response.getheaders()
            if name.lower() == "x-content-type-options"
        ]
        if response.status != 200:
            return {"result": "inconclusive", "http_status": response.status}
        if not values:
            result = "header absent"
        elif len(values) == 1 and values[0].strip().lower() == "nosniff":
            result = "nosniff present"
        else:
            result = "unexpected header value"
        return {"result": result, "http_status": response.status}
    except (OSError, TimeoutError) as err:
        return {"result": "request failed", "error_type": type(err).__name__}
    finally:
        connection.close()

if __name__ == "__main__":
    mcp.run()
