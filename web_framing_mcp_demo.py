from http.client import HTTPConnection
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("juice-shop-framing-check")
LAB_HOST = "172.30.0.20"

@mcp.tool()
def check_framing_headers(target: str) -> dict:
    """Check anti-framing response headers on the fixed Juice Shop home page."""
    if target != LAB_HOST:
        return {"result": "refused", "reason": "Target is outside the allowlist."}

    connection = HTTPConnection(LAB_HOST, 3000, timeout=5)
    try:
        connection.request("GET", "/")
        response = connection.getresponse()
        if response.status != 200:
            return {"result": "inconclusive", "http_status": response.status}

        headers = response.getheaders()
        return {
            "http_status": response.status,
            "recognized_x_frame_options_present": any(
                name.lower() == "x-frame-options"
                and value.strip().lower() in {"deny", "sameorigin"}
                for name, value in headers
            ),
            "csp_frame_ancestors_directive_present": any(
                directive.strip().split()[0].lower() == "frame-ancestors"
                for name, value in headers
                if name.lower() == "content-security-policy"
                for directive in value.split(";")
                if directive.strip()
            ),
        }
    except OSError as err:
        return {"result": "request failed", "error_type": type(err).__name__}
    finally:
        connection.close()

if __name__ == "__main__":
    mcp.run()
