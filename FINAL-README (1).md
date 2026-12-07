# AI Security Analyst for an Isolated Lab

IT7075 · Applied AI for Cybersecurity

This project compares three ways of turning lab evidence into a security
report: a model-only report, a report grounded in a knowledge base, and an
MCP workflow with human approval. Testing is limited to the team's private
Jetstream2 lab: OWASP Juice Shop on the web side and Metasploitable on the
service side.

## Where to start

- **Juice Shop notebook:** The `part3_web...` notebook contains the saved web
  findings, Ollama and Claude comparison, live MCP outputs, and the two-sided
  rehearsal. Start with the saved outputs near the bottom.
- **Service notebook:** Partner A's `Final` notebook contains the service
  inventory, saved service-check results, and initial reporting experiments.
- **MCP tools:** `recon_server.py` contains Partner A's service tools.
  The three `web_*_mcp_demo.py` files contain the manual web checks.
  `stage3_saved_evidence_mcp.py` contains the offline rehearsal tools.
- **References:** `web_security_kb.md` and `cve_knowledge_base.md` contain the
  guidance for each side. `SOURCES.md` lists the supporting references.

Read the saved notebook outputs before running anything. Do not use
**Run All**: some cells install packages, write files, or make live calls.
Keep API keys, `.env` files, and Jupyter tokens out of the repository.

## Verified results

| Area | Result |
|---|---|
| Web MCP | Three manually approved live checks: `nosniff` present, a recognized `X-Frame-Options` value present, and HTTP 200 without an HTTPS redirect on the tested request. |
| Service MCP | One manually approved live FTP banner call returned `220 (vsFTPd 2.3.4)`. The banner does not confirm a backdoored build. |
| Scope and approval | An out-of-scope refusal and blank-approval blocks were recorded. These are evidence for the paths tested, not proof for every tool. |
| Two-sided rehearsal | Ollama ordered two saved-evidence MCP calls. Each required its own typed `APPROVE`, and both succeeded. The rehearsal sent no traffic to either lab target. |

## Still open

- The shared **live** Stage 3 run has not been demonstrated. The saved-evidence
  rehearsal is not a substitute.
- The web checks returned two controls present and one configuration gap.
  They are not three separate vulnerabilities.
- Only the FTP banner has been verified through live service-side MCP in
  the saved team notebook. Keep the other service results labeled according
  to how they were collected.
- Update the team report and finish the joint video and signed contributions
  statement before submission.
