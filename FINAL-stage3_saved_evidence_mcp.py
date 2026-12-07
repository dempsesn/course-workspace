from mcp.server.fastmcp import FastMCP

mcp = FastMCP("stage3-saved-evidence")

@mcp.tool()
def web_evidence() -> dict:
    """Return saved Juice Shop transport evidence and its matching web guidance."""
    return {
        "finding": "WEB-02",
        "observed": "The live web MCP check returned HTTP 200 without a redirect.",
        "guidance": "web_security_kb.md: Cleartext HTTP without TLS",
        "source": "https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html",
        "limit": "HTTPS availability and sensitive-data exposure were not tested.",
    }

@mcp.tool()
def service_evidence() -> dict:
    """Return the saved Metasploitable FTP banner and relevant service guidance."""
    return {
        "finding": "Service-side FTP banner",
        "observed": "The live service MCP check returned 220 (vsFTPd 2.3.4).",
        "guidance": "cve_knowledge_base.md: vsftpd 2.3.4 Backdoor (Port 21)",
        "source": "https://nvd.nist.gov/vuln/detail/CVE-2011-2523",
        "limit": "The advisory is relevant to version review. The banner does not confirm a backdoored build.",
    }

if __name__ == "__main__":
    mcp.run()
