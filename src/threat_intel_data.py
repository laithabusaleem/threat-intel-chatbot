from typing import List
from langchain_core.documents import Document


THREAT_INTEL_CORPUS = [
    {
        "title": "Mirai Botnet Overview",
        "content": """Mirai is an IoT-targeting botnet first discovered in 2016. It infects IoT devices 
through default credentials and weak passwords. Mirai uses several exploit techniques to achieve 
remote code execution on vulnerable devices including D-Link, TP-Link, and other routers. The botnet 
is known for massive DDoS campaigns exceeding 1Tbps. Indicators include scanning for telnet ports 
(23, 2323) and SSH ports. The source code was leaked in 2016, spawning numerous variants like Omni, 
Satori, and Okiru. Mitigation focuses on credential hardening and network segmentation for IoT devices.""",
    },
    {
        "title": "APT28 (Fancy Bear) TTP Profile",
        "content": """APT28, attributed to Russia's GRU, targets governments, military, and defense 
contractors. TTPs include spear-phishing with malicious Office documents, credential harvesting 
via fake portals, and exploitation of zero-days in Windows and browsers. Persistence mechanisms: 
Registry run keys, scheduled tasks, and DLL hijacking. Lateral movement via Pass-the-Hash and 
Kerberoasting. Known tools: X-Agent, X-Tunnel, and customized backdoors. C2 communication often 
uses HTTPS with legitimate-looking domains. APT28 campaigns are highly persistent and well-resourced.""",
    },
    {
        "title": "Cobalt Strike Framework Abuse",
        "content": """Cobalt Strike is a commercial penetration testing framework frequently abused 
by threat actors post-compromise. Beacons use malleable C2 profiles to evade detection. Network 
indicators: consistent JA3 fingerprints, DNS beaconing, and HTTPS communications to attacker IPs. 
Behavioral: token stealing via Mimikatz, privilege escalation via Named Pipe Impersonation, and 
lateral movement via PsExec/SMB. Detection methods: memory scanning, network traffic analysis, 
EDR telemetry. Known users: FIN7, Wizard Spider, APT29. Indicators include specific exports 
(BeaconCompatibilityVersion) in DLL payloads.""",
    },
    {
        "title": "Emotet Banking Trojan Campaign",
        "content": """Emotet is a modular banking trojan active from 2014-2021. Distribution: malicious 
email attachments (Word docs with macro payloads). Once installed, Emotet downloads additional modules 
for credential theft, worm propagation, and spam botnet functionality. It uses Process Hollowing and 
DLL injection for stealth. Persistence: Registry entries and scheduled tasks. C2: uses legitimate 
compromised servers; communication is encrypted. Emotet was taken down by Europol in January 2021 
via coordinated law enforcement action. Indicators: specific malware families, registry paths, 
process injection patterns, and known C2 IPs.""",
    },
    {
        "title": "DLL Injection Attack Vectors",
        "content": """DLL injection is a persistence and evasion technique where malicious code 
(typically a DLL) is loaded into a legitimate process. Common methods: Registry injection (SetWindowsHookEx), 
Process Hollowing (create suspended process, replace memory), Reflective DLL Injection (no disk drop), 
and SetThreadContext injection. Commonly targeted processes: svchost.exe, explorer.exe, rundll32.exe. 
Detection: monitor LoadLibrary/GetProcAddress calls, analyze import address tables (IAT), 
hunt for unsigned DLLs in system folders. Behavioral: unusual parent-child processes, 
unexpected network connections from system services.""",
    },
    {
        "title": "Malware Persistence Mechanisms",
        "content": """Malware uses multiple persistence techniques to survive reboots and AV removal. 
Common methods: Registry Run/RunOnce keys (HKLM/HKCU/Software/Microsoft/Windows/CurrentVersion), 
Startup folders (%APPDATA%/Microsoft/Windows/Start Menu/Programs/Startup), Scheduled Tasks (schtasks), 
WMI Event Subscriptions, COM hijacking, and AppInit DLLs. Advanced: Windows Defender evasion via 
tamper detection disabling, UAC bypass techniques, and kernel-level rootkits. Detection: monitor 
registry modifications, audit scheduled tasks, file integrity monitoring on startup folders, 
EDR telemetry on process creation and file writes.""",
    },
    {
        "title": "Kerberoasting Attack Technique",
        "content": """Kerberoasting exploits Kerberos authentication to crack service account passwords. 
Attacker requests Service Ticket (TGS) for any SPN (Service Principal Name), then cracks offline 
using GPU-accelerated dictionary attacks. No special privileges required; any domain user can perform. 
Weak service account passwords are the vulnerability. Indicators: TGS-REQ requests from non-privileged users, 
large volumes of 4769 events (failed TGS requests), anomalous Kerberos traffic patterns. Mitigation: 
enforce strong service account passwords, use managed service accounts (gMSA), monitor for TGS activity. 
Tools: Rubeus, Empire, Bloodhound for enumeration.""",
    },
    {
        "title": "Ransomware Behavior Indicators",
        "content": """Ransomware typically follows a pattern: initial access (phishing, RDP, VPN), 
lateral movement (credential theft), data exfiltration (Rclone, MEGAsync), then encryption. 
Indicators: high-volume file operations (encryption activity), unusual process behavior (CryptEncrypt API calls), 
mass file modifications with suspicious extensions, sudden deletion of shadow copies (vssadmin), 
and ransom note files in multiple directories. Network indicators: C2 communication patterns, 
data exfiltration to cloud storage, SMTP traffic for spam campaigns. Notable families: 
Conti, REvil, LockBit. Detection: filesystem monitoring, behavior analysis, EDR telemetry, 
network segmentation to prevent lateral spread.""",
    },
    {
        "title": "Zero-Day Exploitation in Windows",
        "content": """Zero-day vulnerabilities are previously unknown flaws exploited before patches exist. 
Recent Windows zero-days: PrintNightmare (CVE-2021-1675), ProxyLogon (Exchange RCE), and kernel 
elevation-of-privilege bugs. Exploitation chain typically: initial RCE → privilege escalation → persistence. 
Detection challenges: no signature-based detection available. Mitigation: promptly apply patches once available, 
restrict admin rights, monitor for exploitation attempts (unusual process creation, registry tampering), 
implement kernel exploit protections (KPP), use memory tagging extension (MTE). Advanced attackers 
(APTs) often hold zero-days for high-value targets.""",
    },
    {
        "title": "Threat Actor: APT29 (Cozy Bear)",
        "content": """APT29, attributed to Russia's SVR, targets governments, think tanks, and IT vendors. 
Known for sophisticated supply-chain attacks and advanced techniques. TTPs: spear-phishing with 
Office exploits, execution of PowerShell scripts (living-off-the-land), credential dumping via LSASS 
memory access, and lateral movement using legitimate credentials. Tools: Mimikatz, Bloodhound, custom 
backdoors (SUNBURST - SolarWinds supply chain attack). C2 uses encrypted channels and legitimate services 
(Slack, OneDrive). Persistence: WMI event subscriptions, scheduled tasks, registry modifications. 
APT29 is highly persistent and focuses on long-term espionage rather than rapid exploitation.""",
    },
]


def create_threat_intel_documents() -> List[Document]:
    """Convert threat intel corpus to LangChain Documents."""
    documents = []
    for idx, item in enumerate(THREAT_INTEL_CORPUS):
        doc = Document(
            page_content=item["content"],
            metadata={"title": item["title"], "doc_id": idx},
        )
        documents.append(doc)
    return documents
