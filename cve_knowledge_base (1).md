# Network & Service Vulnerability Knowledge Base (Partner A)

## vsftpd 2.3.4 Backdoor (Port 21)
- **ID:** CVE-2011-2523 | CWE-912 (Hidden Functionality)
- **Severity:** Critical
- **Evidence:** Banner `220 (vsFTPd 2.3.4)`
- **Remediation:** Upgrade vsftpd to version 3.0.5 or later from verified OS repositories.
- **Source:** https://nvd.nist.gov/vuln/detail/CVE-2011-2523

## Anonymous FTP Authentication Enabled (Port 21)
- **ID:** CWE-306 (Missing Authentication for Critical Function) | CWE-284
- **Severity:** Medium
- **Evidence:** Successful unauthenticated login as `anonymous` and directory listing via `NLST`
- **Remediation:** Disable anonymous access by setting `anonymous_enable=NO` in `/etc/vsftpd.conf` and restarting the service.
- **Source:** https://cwe.mitre.org/data/definitions/306.html

## OpenSSH 4.7p1 Weaknesses (Port 22)
- **ID:** CVE-2008-0166 | CWE-330 (Use of Insufficiently Random Values)
- **Severity:** High
- **Evidence:** `OpenSSH 4.7p1 Debian 8ubuntu1`
- **Remediation:** Upgrade OpenSSH to 8.9+ and regenerate all host and user SSH keys.
- **Source:** https://nvd.nist.gov/vuln/detail/CVE-2008-0166

## Cleartext Telnet Service Exposed (Port 23)
- **ID:** CWE-319 (Cleartext Transmission of Sensitive Information)
- **Severity:** High
- **Evidence:** Open TCP port 23 running `Linux telnetd` without transport encryption
- **Remediation:** Disable the Telnet daemon in `/etc/inetd.conf` and enforce encrypted SSHv2 for remote administration.
- **Source:** https://cwe.mitre.org/data/definitions/319.html

## Apache httpd 2.2.8 End-of-Life & Multiple Flaws (Port 80)
- **ID:** CVE-2011-3192 | CWE-400 (Uncontrolled Resource Consumption)
- **Severity:** High
- **Evidence:** `Apache httpd 2.2.8 ((Ubuntu) DAV/2)`
- **Remediation:** Upgrade Apache HTTP Server to the supported 2.4.x branch.
- **Source:** https://nvd.nist.gov/vuln/detail/CVE-2011-3192

## Samba smbd 3.0.20 Username Map Script Command Execution (Ports 139/445)
- **ID:** CVE-2007-2447 | CWE-78 (OS Command Injection)
- **Severity:** Critical
- **Evidence:** `Samba smbd 3.0.20-Debian` detected on TCP ports 139 and 445
- **Remediation:** Upgrade Samba to a patched supported release (3.0.25 or newer) and restrict SMB network exposure.
- **Source:** https://nvd.nist.gov/vuln/detail/CVE-2007-2447

## UnrealIRCd 3.2.8.1 Trojanized Backdoor Distribution (Port 6667)
- **ID:** CVE-2010-2075 | CWE-912 (Hidden Functionality)
- **Severity:** Critical
- **Evidence:** IRC daemon listening on TCP port 6667 (`UnrealIRCd`)
- **Remediation:** Replace the installation with a verified checksum-validated UnrealIRCd release (3.2.8.1-patched or newer).
- **Source:** https://nvd.nist.gov/vuln/detail/CVE-2010-2075
