from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Partner B Web Evidence")

@mcp.tool()
def check_csp_header(header_names: list[str]) -> dict[str, str]:
    """Check previously collected response header names for an enforced CSP header."""
    present = any(name.casefold() == "content-security-policy" for name in header_names)
    return {
        "finding_id": "WEB-01",
        "result": "header present" if present else "header not observed",
        "limitation": "Checks response headers only. Does not verify XSS.",
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")
