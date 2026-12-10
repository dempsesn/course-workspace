"""verify_lab.py: check the capstone lab before you write a scanner.

Run on your Jetstream2 instance, from the lab/ folder:

    python verify_lab.py                 # default model: qwen2.5:14b
    OLLAMA_MODEL=<name> python verify_lab.py

Every line should say PASS. Paste the output into your notebook for Task 1.
"""
import json
import os
import shutil
import socket
import subprocess
import urllib.request


MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:14b")
OLLAMA = "http://localhost:11434"

# What a healthy lab answers on. Sent only to allowlisted addresses.
EXPECTED = {
    "172.30.0.10": {21: "ftp", 22: "ssh", 23: "telnet", 80: "http",
                    139: "netbios", 445: "smb", 3306: "mysql", 5432: "postgresql"},
    "172.30.0.20": {3000: "juice shop"},
}
CONTAINERS = ["service-target", "web-target"]

results = []


def report(ok, what, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {what}" + (f"  ({detail})" if detail else ""))


def run(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        return out.returncode, (out.stdout + out.stderr).strip()
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


# 1. Nmap is installed (python-nmap only drives it).
path = shutil.which("nmap")
report(bool(path), "nmap program on PATH", path or "sudo apt install -y nmap")

# 2. Containers are up and publish no ports.
code, out = run(["docker", "ps", "--filter", "label=com.docker.compose.project=it7075-lab",
                 "--format", "{{.Names}}\t{{.Ports}}"])   # lab containers only, not the Web Desktop's
if code != 0:
    report(False, "docker reachable", out.splitlines()[-1] if out else "docker not found")
else:
    running = dict(line.split("\t", 1) if "\t" in line else (line, "")
                   for line in out.splitlines() if line)
    for name in CONTAINERS:
        report(name in running, f"container {name} running")
    published = {n: p for n, p in running.items() if "->" in p}
    report(not published, "no lab container publishes a port",
           "; ".join(f"{n}: {p}" for n, p in published.items()) or "")

# 3. Target services answer. Only these fixed lab addresses are contacted.
for ip, ports in EXPECTED.items():
    for port, label in ports.items():
        try:
            with socket.create_connection((ip, port), timeout=3):
                report(True, f"{ip}:{port} {label} open")
        except OSError as e:
            report(False, f"{ip}:{port} {label} open", e.strerror or str(e))

# 4. The hosted model answers on localhost and can call tools.
try:
    with urllib.request.urlopen(f"{OLLAMA}/api/tags", timeout=5) as r:
        names = [m["name"] for m in json.load(r).get("models", [])]
    have = any(n == MODEL or n.startswith(MODEL + ":") for n in names)
    report(have, f"Ollama has {MODEL}", "" if have else f"ollama pull {MODEL}")
    if have:
        req = urllib.request.Request(f"{OLLAMA}/api/show", data=json.dumps({"model": MODEL}).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            caps = json.load(r).get("capabilities")
        if caps is None:
            print(f"INFO  this Ollama does not report capabilities; confirm {MODEL} supports tools")
        else:
            report("tools" in caps, f"{MODEL} supports tool calling", ", ".join(caps))
except OSError as e:
    report(False, "Ollama answers at localhost:11434", str(e))

print(f"\n{sum(results)}/{len(results)} checks passed.")
raise SystemExit(0 if all(results) else 1)
