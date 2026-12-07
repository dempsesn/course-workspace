import ipaddress
import socket
import subprocess
import ftplib
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("PartnerA-Service-Recon")

# Shared lab allowlist (exact IPs only, fail-closed)
ALLOWED_TARGETS = {"172.30.0.10", "172.30.0.20"}


def enforce_scope(target_ip: str) -> str:
    """Validate IP format and block any target outside ALLOWED_TARGETS before network I/O."""
    try:
        clean_ip = str(ipaddress.ip_address(target_ip.strip()))
    except ValueError as exc:
        raise ValueError(f"SCOPE BLOCK: '{target_ip}' is not a valid IPv4/IPv6 address.") from exc

    if clean_ip not in ALLOWED_TARGETS:
        raise PermissionError(
            f"SCOPE REFUSAL: '{clean_ip}' is outside the authorized lab allowlist {sorted(ALLOWED_TARGETS)}."
        )
    return clean_ip


@mcp.tool()
def nmap_service_audit(target_ip: str, ports: str = "21,22,23,25,80,111,139,445,512,513,514,1099,1524,2121,3306,5432,5900,6667,8009,8180") -> str:
    """
    Enumerate exact service versions and safe default metadata scripts (nmap -sV -sC)
    on specific TCP ports of an allowed lab host. Mirrors Metasploit auxiliary/scanner/portscan.
    """
    clean_ip = enforce_scope(target_ip)
    safe_ports = "".join(ch for ch in ports if ch.isdigit() or ch == ",")
    if not safe_ports:
        return "Error: Provide a comma-separated list of numeric TCP ports."

    cmd = ["nmap", "-sV", "-sC", "-p", safe_ports, "--open", clean_ip]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return res.stdout if res.returncode == 0 else f"Nmap error: {res.stderr}"


@mcp.tool()
def grab_tcp_banner(target_ip: str, port: int) -> str:
    """
    Connect to a single TCP port on an allowed host and read its raw welcome banner.
    Mirrors Metasploit auxiliary/scanner/misc/banner_grab.
    """
    clean_ip = enforce_scope(target_ip)
    port_num = int(port)
    if not (1 <= port_num <= 65535):
        return "Error: Port must be between 1 and 65535."

    try:
        with socket.create_connection((clean_ip, port_num), timeout=5.0) as sock:
            sock.settimeout(3.0)
            try:
                data = sock.recv(1024)
            except socket.timeout:
                sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
                data = sock.recv(1024)
        banner = data.decode("utf-8", errors="replace").strip()
        return f"[{clean_ip}:{port_num}] Banner:\n{banner or '[Empty response]'}"
    except Exception as exc:
        return f"[{clean_ip}:{port_num}] Connection error: {exc}"


@mcp.tool()
def check_anonymous_ftp(target_ip: str, port: int = 21) -> str:
    """
    Test whether an FTP service on an allowed host permits anonymous login and list root entries.
    Mirrors Metasploit auxiliary/scanner/ftp/anonymous.
    """
    clean_ip = enforce_scope(target_ip)
    try:
        ftp = ftplib.FTP()
        ftp.connect(clean_ip, int(port), timeout=5)
        banner = ftp.getwelcome()
        ftp.login(user="anonymous", passwd="security-audit@lab.local")
        entries = ftp.nlst()
        ftp.quit()
        return f"[{clean_ip}:{port}] Anonymous FTP ENABLED.\nBanner: {banner}\nRoot listing: {entries}"
    except Exception as exc:
        return f"[{clean_ip}:{port}] Anonymous FTP denied or unreachable: {exc}"


@mcp.tool()
def enum_smb_shares(target_ip: str) -> str:
    """
    Enumerate SMB shares and access permissions on an allowed host using Nmap smb-enum-shares.
    Mirrors Metasploit auxiliary/scanner/smb/smb_enumshares.
    """
    clean_ip = enforce_scope(target_ip)
    cmd = ["nmap", "-p", "139,445", "--script", "smb-enum-shares", clean_ip]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return res.stdout if res.returncode == 0 else f"SMB enumeration error: {res.stderr}"


if __name__ == "__main__":
    mcp.run()
