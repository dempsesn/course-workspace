from http.client import HTTPConnection
from urllib.parse import urlsplit
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("juice-shop-redirect-check")
LAB_HOST = "172.30.0.20"

@mcp.tool()
def check_https_redirect(target: str) -> dict:
    """Check whether the fixed Juice Shop HTTP home page redirects to HTTPS."""
    if target != LAB_HOST:
        return {"result": "refused", "reason": "Target is outside the allowlist."}

    connection = HTTPConnection(LAB_HOST, 3000, timeout=5)
    try:
        connection.request("GET", "/")
        response = connection.getresponse()
        location = response.getheader("Location") or ""
        if response.status in {301, 302, 303, 307, 308}:
            result = (
                "redirect to HTTPS observed"
                if urlsplit(location).scheme.lower() == "https"
                else "redirect observed, but not directly to HTTPS"
            )
        elif response.status == 200:
            result = "HTTP 200 without redirect"
        else:
            result = "inconclusive"
        return {"http_status": response.status, "result": result}
    except (OSError, ValueError) as err:
        return {"result": "check failed", "error_type": type(err).__name__}
    finally:
        connection.close()

if __name__ == "__main__":
    mcp.run()
