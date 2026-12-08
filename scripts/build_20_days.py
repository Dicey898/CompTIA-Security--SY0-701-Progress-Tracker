import os
import sys
import json
import re

# Ensure scripts dir is in sys.path
sys.path.insert(0, os.path.dirname(__file__))

from build_domain1 import get_domain1_flashcards
from build_domain2 import get_domain2_flashcards
from build_domain3 import get_domain3_flashcards
from build_domain4 import get_domain4_flashcards
from build_domain5 import get_domain5_flashcards
from build_reference import (
    get_ports_flashcards,
    get_acronyms_flashcards,
    get_formulas_flashcards,
)

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PLAYLIST_URL = "https://www.youtube.com/playlist?list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv"

with open(os.path.join(os.path.dirname(__file__), "direct_playlist_videos.json"), "r", encoding="utf-8") as f:
    videos = json.load(f)

v_by_idx = {v["index"]: v for v in videos}

def sanitize_tsv_field(text: str) -> str:
    cleaned = text.replace("\t", "    ")
    cleaned = cleaned.replace("\r\n", "<br>").replace("\n", "<br>").replace("\r", "<br>")
    return cleaned

def write_tsv(filepath: str, cards: list, day_tag: str = None):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("#separator:tab\n")
        f.write("#html:true\n")
        f.write("#tags column:3\n")
        for front, back, tags in cards:
            tag_str = tags
            if day_tag and day_tag not in tag_str:
                tag_str = f"{day_tag} {tag_str}"
            f_clean = sanitize_tsv_field(front)
            b_clean = sanitize_tsv_field(back)
            t_clean = sanitize_tsv_field(tag_str)
            f.write(f"{f_clean}\t{b_clean}\t{t_clean}\n")

# 20-Day Mapping with exact video indices and card distributions
def get_20_day_mapping():
    d1 = get_domain1_flashcards()
    d2 = get_domain2_flashcards()
    d3 = get_domain3_flashcards()
    d4 = get_domain4_flashcards()
    d5 = get_domain5_flashcards()
    ports = get_ports_flashcards()
    acronyms = get_acronyms_flashcards()
    formulas = get_formulas_flashcards()
    
    plan = {}
    
    # Day 01: Security Controls, CIA Triad & Zero Trust
    plan["Day 01"] = {
        "title": "Security Controls, CIA Triad & Zero Trust",
        "domain": "Domain 1: General Security Concepts",
        "objective": "1.1 Security Controls & 1.2 Fundamental Concepts",
        "video_indices": [1, 2, 3, 4, 5, 6, 7],
        "vault_notes": [
            "01 - Domain 1 - General Security Concepts/1.1 - Security Controls & Types.md",
            "01 - Domain 1 - General Security Concepts/1.2 - Fundamental Security Concepts & Zero Trust.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 001 - SY0-701 Exam Structure, Strategy & PBQ Mastery.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 002 - Security Controls - Categories & Functional Types.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 003 - The CIA Triad - Deep-Dive & Safeguards.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 004 - Non-Repudiation - Digital Signatures & Cryptographic Proof.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 005 - AAA Framework - Identification & Authentication Factors.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 006 - Gap Analysis - Baselines, Benchmarking & Frameworks.md",
            "00 - 20-Day Study Plan/Day 01 - Deep Dives/Video 007 - Zero Trust Architecture - NIST SP 800-207 & Planes.md"
        ],
        "cards": [c for c in d1 if any(k in c[2] for k in ["1.1", "CIA", "NonRepudiation", "AAA", "ZeroTrust", "GapAnalysis"])]
    }
    
    # Day 02: Physical Security, Deception & Change Management
    plan["Day 02"] = {
        "title": "Physical Security, Deception & Change Management",
        "domain": "Domain 1: General Security Concepts",
        "objective": "1.2 Physical Security & 1.3 Change Management",
        "video_indices": [8, 9, 10, 11],
        "vault_notes": [
            "01 - Domain 1 - General Security Concepts/1.2 - Fundamental Security Concepts & Zero Trust.md",
            "01 - Domain 1 - General Security Concepts/1.3 - Change Management & Security Impact.md",
            "00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 008 - Physical Security - Barriers, Access Control & Surveillance.md",
            "00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 009 - Deception and Disruption - Honeypots, Honeytokens & Sinkholes.md",
            "00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 010 - Change Management - RFCs, CAB & Impact Analysis.md",
            "00 - 20-Day Study Plan/Day 02 - Deep Dives/Video 011 - Technical Change Management - Version Control, CI-CD & Backout Plans.md"
        ],
        "cards": [c for c in d1 if any(k in c[2] for k in ["PhysicalSecurity", "Deception", "1.3"])]
    }
    
    # Day 03: Cryptography, PKI, Digital Certificates & Key Exchange
    plan["Day 03"] = {
        "title": "Cryptography, PKI, Certificates & Key Exchange",
        "domain": "Domain 1: General Security Concepts",
        "objective": "1.4 Cryptographic Solutions & PKI",
        "video_indices": [12, 13, 14, 15, 16, 17, 18, 19],
        "vault_notes": [
            "01 - Domain 1 - General Security Concepts/1.4 - Cryptography, PKI & Encryption Solutions.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 012 - Public Key Infrastructure - CA, RA, CRL & OCSP Stapling.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 013 - Encrypting Data - Symmetric vs Asymmetric Ciphers & Data States.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 014 - Key Exchange - Diffie-Hellman, ECDHE & Perfect Forward Secrecy.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 015 - Encryption Technologies - TPM, HSM, Key Stretching & Post-Quantum.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 016 - Obfuscation - Steganography, Tokenization & Data Masking.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 017 - Hashing and Digital Signatures - SHA-2, SHA-3, HMAC & Non-Repudiation.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 018 - Blockchain Technology - Distributed Ledgers, Immutability & Smart Contracts.md",
            "00 - 20-Day Study Plan/Day 03 - Deep Dives/Video 019 - Certificates - X.509, Formats, Wildcards & SAN Types.md"
        ],
        "cards": [c for c in d1 if "1.4" in c[2]]
    }
    
    # Day 04: Threat Actors, Vectors & Social Engineering
    plan["Day 04"] = {
        "title": "Threat Actors, Vectors & Social Engineering",
        "domain": "Domain 2: Threats, Vulnerabilities & Mitigations",
        "objective": "2.1 Threat Actors, 2.2 Vectors & 2.4 Social Engineering",
        "video_indices": [20, 21, 22, 23, 24, 25],
        "vault_notes": [
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.1 - Threat Actors & Motivations.md",
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.2 - Threat Vectors & Attack Surfaces.md",
            "00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 020 - Threat Actors - APTs, Organized Crime, Insiders & Motivations.md",
            "00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 021 - Common Threat Vectors - Attack Surfaces, Supply Chain & Shadow IT.md",
            "00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 022 - Phishing - Spear Phishing, Whaling, Vishing, Smishing & BEC.md",
            "00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 023 - Impersonation - Pretexting, Brand Spoofing & Typosquatting.md",
            "00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 024 - Watering Hole Attacks - Reconnaissance, Compromise & Drive-By Delivery.md",
            "00 - 20-Day Study Plan/Day 04 - Deep Dives/Video 025 - Other Social Engineering - Cialdini Principles, Baiting & Misinformation.md"
        ],
        "cards": [c for c in d2 if any(k in c[2] for k in ["2.1", "2.2", "SupplyChain", "SocialEngineering"])]
    }
    
    # Day 05: Software, Memory & System Vulnerabilities
    plan["Day 05"] = {
        "title": "Memory, Software & System Vulnerabilities",
        "domain": "Domain 2: Threats, Vulnerabilities & Mitigations",
        "objective": "2.3 Vulnerability Types & Exposures",
        "video_indices": [26, 27, 28, 29, 30],
        "vault_notes": [
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.3 - Vulnerability Types & Exposures.md",
            "00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 026 - Memory Injections - DLL Injection, Process Hollowing & Defenses.md",
            "00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 027 - Buffer Overflows - Stack, Heap, Integer Overflows & ASLR-DEP.md",
            "00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 028 - Race Conditions - TOCTOU, TOC-TOU Exploits & Locking Defenses.md",
            "00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 029 - Malicious Updates - Supply Chain Poisoning, Code Signing & Verification.md",
            "00 - 20-Day Study Plan/Day 05 - Deep Dives/Video 030 - Operating System Vulnerabilities - Kernel Flaws, Zero-Days & Patch Management.md"
        ],
        "cards": [c for c in d2 if any(k in c[2] for k in ["Vulnerabilities", "Directory Traversal"])]
    }
    
    # Day 06: Web Application Attacks & OWASP Top 10
    plan["Day 06"] = {
        "title": "Web Application Attacks (OWASP Top 10)",
        "domain": "Domain 2: Threats, Vulnerabilities & Mitigations",
        "objective": "2.3 Web, Platform & Zero-Day Vulnerabilities",
        "video_indices": [31, 32, 33, 34, 35, 36, 37, 38, 39],
        "vault_notes": [
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.3 - Vulnerability Types & Exposures.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 031 - SQL Injection - Syntax, Union-Blind SQLi & Parameterized Queries.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 032 - Cross-Site Scripting - Stored, Reflected, DOM XSS, CSRF & SSRF.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 033 - Hardware Vulnerabilities - Firmware, EOL-EOSL & Legacy Systems.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 034 - Virtualization Vulnerabilities - VM Escape, Resource Reuse & Hypervisors.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 035 - Cloud-Specific Vulnerabilities - Shared Responsibility, APIs & Misconfigured Storage.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 036 - Supply Chain Vulnerabilities - Service Providers, Hardware & Dependencies.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 037 - Misconfiguration Vulnerabilities - Default Creds, Open Permissions & Unsecured Services.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 038 - Mobile Device Vulnerabilities - Sideloading, Jailbreaking & Rooting.md",
            "00 - 20-Day Study Plan/Day 06 - Deep Dives/Video 039 - Zero-Day Vulnerabilities - Discovery, Exploit Markets & Compensating Defenses.md"
        ],
        "cards": [c for c in d2 if any(k in c[2] for k in ["WebAttacks", "PlatformVulns"])]
    }
    
    # Day 07: Malware Classifications & Core Network Ports (Part 1)
    plan["Day 07"] = {
        "title": "Malware Types, LOLBins & Core Ports Drill",
        "domain": "Domain 2 & Reference",
        "objective": "2.4 Malware & Core Network Ports",
        "video_indices": [40, 41, 42, 43],
        "vault_notes": [
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.4 - Indicators of Malicious Activity (Malware, Social Eng, Network Attacks).md",
            "06 - Reference and Cheat Sheets/CompTIA Security+ Ports and Protocols Master Reference.md"
        ],
        "cards": [c for c in d2 if "Malware" in c[2]] + ports[:12]
    }
    
    # Day 08: Network, Wireless, Password Attacks & Enterprise Mitigations
    plan["Day 08"] = {
        "title": "Network, Wireless & Password Attacks & Mitigations",
        "domain": "Domain 2: Threats, Vulnerabilities & Mitigations",
        "objective": "2.4 Attacks & 2.5 Mitigations",
        "video_indices": [44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56],
        "vault_notes": [
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.4 - Indicators of Malicious Activity (Malware, Social Eng, Network Attacks).md",
            "02 - Domain 2 - Threats Vulnerabilities and Mitigations/2.5 - Enterprise Mitigation Techniques.md"
        ],
        "cards": [c for c in d2 if any(k in c[2] for k in ["NetworkAttacks", "WirelessAttacks", "PhysicalAttacks", "PasswordAttacks", "CryptographicAttacks", "2.5"])]
    }
    
    # Day 09: Cloud Architecture Models, Virtualization & Containers
    plan["Day 09"] = {
        "title": "Cloud Models, Virtualization & Containers",
        "domain": "Domain 3: Security Architecture",
        "objective": "3.1 Cloud & Virtualization Architecture",
        "video_indices": [57, 58, 59, 60],
        "vault_notes": [
            "03 - Domain 3 - Security Architecture/3.1 - Architecture Models, Cloud & Virtualization.md"
        ],
        "cards": [c for c in d3 if any(k in c[2] for k in ["CloudSecurity", "Virtualization"])]
    }
    
    # Day 10: Secure Infrastructure Design, Firewalls, Proxies & Appliances
    plan["Day 10"] = {
        "title": "Infrastructure Design, Firewalls & Proxies",
        "domain": "Domain 3: Security Architecture",
        "objective": "3.2 Infrastructure Design & Appliances",
        "video_indices": [61, 62, 63, 64, 65],
        "vault_notes": [
            "03 - Domain 3 - Security Architecture/3.2 - Securing Infrastructure & Network Design.md"
        ],
        "cards": [c for c in d3 if "NetworkArchitecture" in c[2]]
    }
    
    # Day 11: Secure Protocols, VPNs & Master Ports Drill (Part 2)
    plan["Day 11"] = {
        "title": "Secure Protocols, VPNs & Ports Drill (Part 2)",
        "domain": "Domain 3 & Reference",
        "objective": "3.2 Secure Protocols, VPNs & Port Mastery",
        "video_indices": [66, 67],
        "vault_notes": [
            "03 - Domain 3 - Security Architecture/3.2 - Securing Infrastructure & Network Design.md",
            "06 - Reference and Cheat Sheets/CompTIA Security+ Ports and Protocols Master Reference.md"
        ],
        "cards": [c for c in d3 if "SecureProtocols" in c[2]] + ports[12:]
    }
    
    # Day 12: Data Protection, Sanitization (NIST 800-88) & Hardware Security
    plan["Day 12"] = {
        "title": "Data Protection, Sanitization & Hardware Security",
        "domain": "Domain 3: Security Architecture",
        "objective": "3.3 Data Protection & Media Sanitization",
        "video_indices": [68, 69, 70],
        "vault_notes": [
            "03 - Domain 3 - Security Architecture/3.3 - Data Protection Strategies & Sanitization.md"
        ],
        "cards": [c for c in d3 if any(k in c[2] for k in ["DataProtection", "DataSanitization", "HardwareSecurity"])]
    }
    
    # Day 13: High Availability, RAID, Backups & Disaster Recovery
    plan["Day 13"] = {
        "title": "High Availability, RAID, Backups & Disaster Recovery",
        "domain": "Domain 3: Security Architecture",
        "objective": "3.4 Resilience & Business Continuity",
        "video_indices": [71, 72, 73, 74, 75],
        "vault_notes": [
            "03 - Domain 3 - Security Architecture/3.4 - Resilience, High Availability & Disaster Recovery.md"
        ],
        "cards": [c for c in d3 if "Resilience" in c[2]]
    }
    
    # Day 14: System Hardening, Endpoint Security (EDR and XDR) & Asset Management
    plan["Day 14"] = {
        "title": "System Hardening, EDR and XDR & Asset Management",
        "domain": "Domain 4: Security Operations",
        "objective": "4.1 Baseline Hardening & 4.2 Asset Management",
        "video_indices": [76, 77, 78, 79, 80, 81],
        "vault_notes": [
            "04 - Domain 4 - Security Operations/4.1 - Baseline Security & System Hardening.md",
            "04 - Domain 4 - Security Operations/4.2 - Asset Management (Hardware, Software, Data).md"
        ],
        "cards": [c for c in d4 if any(k in c[2] for k in ["Hardening", "EndpointSecurity", "MobileSecurity"])]
    }
    
    # Day 15: Vulnerability Management & Penetration Testing
    plan["Day 15"] = {
        "title": "Vulnerability Management & Penetration Testing",
        "domain": "Domain 4: Security Operations",
        "objective": "4.3 Vulnerability Management & Pen Testing",
        "video_indices": [82, 83, 84, 85, 86],
        "vault_notes": [
            "04 - Domain 4 - Security Operations/4.3 - Vulnerability Management & Penetration Testing.md"
        ],
        "cards": [c for c in d4 if any(k in c[2] for k in ["VulnerabilityManagement", "PenetrationTesting"])]
    }
    
    # Day 16: Enterprise Capabilities: Email Security, SIEM & SOAR
    plan["Day 16"] = {
        "title": "Email Security Gateways, SIEM & SOAR",
        "domain": "Domain 4: Security Operations",
        "objective": "4.4 Enterprise Capabilities (SPF/DKIM/DMARC, SIEM/SOAR)",
        "video_indices": [87, 88, 89, 90, 91, 92, 93, 94, 95],
        "vault_notes": [
            "04 - Domain 4 - Security Operations/4.4 - Modifying Enterprise Security Capabilities.md"
        ],
        "cards": [c for c in d4 if any(k in c[2] for k in ["MailSecurity", "SecOps"])]
    }
    
    # Day 17: IAM, Directory Services, Kerberos, 802.1X & Access Models
    plan["Day 17"] = {
        "title": "IAM, Directory Services, 802.1X & Access Control",
        "domain": "Domain 4: Security Operations",
        "objective": "4.5 Identity and Access Management & 4.6 Automation",
        "video_indices": [96, 97, 98, 99, 100],
        "vault_notes": [
            "04 - Domain 4 - Security Operations/4.5 - Identity and Access Management (IAM) & Federation.md",
            "04 - Domain 4 - Security Operations/4.6 - Automation, Orchestration & Secure DevOps.md"
        ],
        "cards": [c for c in d4 if any(k in c[2] for k in ["Protocols", "PAM", "802.1X", "WirelessSecurity", "Federation", "AccessControl", "MFA"])]
    }
    
    # Day 18: Incident Response Lifecycle, Digital Forensics & Volatility
    plan["Day 18"] = {
        "title": "Incident Response, Digital Forensics & Volatility",
        "domain": "Domain 4: Security Operations",
        "objective": "4.7 Forensics & Logging, 4.8 IR, 4.9 Personnel Security",
        "video_indices": [101, 102, 103, 104],
        "vault_notes": [
            "04 - Domain 4 - Security Operations/4.7 - Forensic Investigation, Logging & Data Sources.md",
            "04 - Domain 4 - Security Operations/4.8 - Incident Response Procedures & Lifecycle.md",
            "04 - Domain 4 - Security Operations/4.9 - Personnel Security & Security Awareness.md"
        ],
        "cards": [c for c in d4 if any(k in c[2] for k in ["DevSecOps", "Forensics", "LogAnalysis", "IncidentResponse", "PersonnelSecurity", "4.0"])]
    }
    
    # Day 19: Governance, Frameworks, Quantitative Risk & Agreements
    plan["Day 19"] = {
        "title": "Governance, Quantitative Risk & Agreements",
        "domain": "Domain 5: Security Program Management",
        "objective": "5.1 Governance, 5.2 Risk Analysis & 5.3 Third-Party Risk",
        "video_indices": [105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
        "vault_notes": [
            "05 - Domain 5 - Security Program Management and Oversight/5.1 - Governance, Policies, Standards & Frameworks.md",
            "05 - Domain 5 - Security Program Management and Oversight/5.2 - Risk Management & Quantitative Formulas.md",
            "05 - Domain 5 - Security Program Management and Oversight/5.3 - Third-Party Risk Assessment & Agreements.md"
        ],
        "cards": [c for c in d5 if any(k in c[2] for k in ["Governance", "Frameworks", "RiskFormulas", "RiskManagement", "BIA", "ThirdPartyRisk"])] + formulas
    }
    
    # Day 20: Compliance, Audits, SOC Reports & PBQ Master Simulation
    plan["Day 20"] = {
        "title": "Compliance, SOC Reports & PBQ Master Readiness",
        "domain": "Domain 5 & Final Review",
        "objective": "5.4 Compliance, 5.5 Audits, 5.6 Training & PBQs",
        "video_indices": [116, 117, 118, 119, 120, 121],
        "vault_notes": [
            "05 - Domain 5 - Security Program Management and Oversight/5.4 - Compliance, Regulations & Privacy.md",
            "05 - Domain 5 - Security Program Management and Oversight/5.5 - Security Audits & SOC Reporting.md",
            "06 - Reference and Cheat Sheets/Performance-Based Questions (PBQ) Strategy Guide.md"
        ],
        "cards": [c for c in d5 if any(k in c[2] for k in ["Compliance", "Privacy", "Audits"])] + acronyms[:15]
    }
    
    return plan

def sanitize_filename(name: str) -> str:
    return name.replace("/", " and ").replace(":", " -").replace("\\", " ").replace("?", "").replace("*", "").replace("\"", "").replace("<", "").replace(">", "").replace("|", "")

def main():
    print("Building Balanced 20-Day CompTIA Security+ SY0-701 Study Plan and Anki Decks...")
    plan = get_20_day_mapping()
    day_keys = sorted(plan.keys(), key=lambda x: int(x.split()[1]))
    
    # Directories
    study_plan_dir = os.path.join(BASE_DIR, "00 - 20-Day Study Plan")
    daily_anki_dir = os.path.join(BASE_DIR, "Anki Decks", "Daily Decks")
    os.makedirs(study_plan_dir, exist_ok=True)
    os.makedirs(daily_anki_dir, exist_ok=True)
    
    # Clean old TSV files in Daily Decks
    for old_tsv in os.listdir(daily_anki_dir):
        if old_tsv.endswith(".tsv"):
            os.remove(os.path.join(daily_anki_dir, old_tsv))
    print("Cleaned old daily TSVs.")
    
    master_cards_with_day_tags = []
    
    # Generate 20 daily notes & TSVs
    for day_key in day_keys:
        info = plan[day_key]
        day_num = day_key.replace(" ", "")
        day_int = int(day_key.split()[1])
        title = info["title"]
        safe_note_title = sanitize_filename(title)
        domain = info["domain"]
        objective = info["objective"]
        v_indices = info["video_indices"]
        vault_notes = info["vault_notes"]
        cards = info["cards"]
        
        # TSV filename
        safe_tsv_title = "".join(c for c in title if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")
        tsv_filename = f"{day_num}_{safe_tsv_title}.tsv"
        tsv_path = os.path.join(daily_anki_dir, tsv_filename)
        
        write_tsv(tsv_path, cards, day_tag=f"SY0-701::{day_num}")
        
        for f, b, t in cards:
            tag_str = f"SY0-701::{day_num} {t}"
            master_cards_with_day_tags.append((f, b, tag_str))
            
        # Build video section with exact direct links
        video_lines = [
            f"▶️ **Course Playlist:** [Professor Messer CompTIA SY0-701 YouTube Playlist]({PLAYLIST_URL})",
            ""
        ]
        for idx in v_indices:
            v_data = v_by_idx[idx]
            video_url = f"https://www.youtube.com/watch?v={v_data['id']}&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index={idx}"
            video_lines.append(f"- [ ] **Video #{idx:03d} – {v_data['title']}** — [▶️ Watch Video on YouTube]({video_url})")
            
        video_section = "\n".join(video_lines)
        
        # Build study notes section
        note_links = "\n".join([f"> [[{vn}]]" for vn in vault_notes])
        
        # Sample card preview
        card_preview = "\n".join([f"{i+1}. **{c[0]}**" for i, c in enumerate(cards[:6])])
        
        # Prev / Next
        prev_title = sanitize_filename(plan[f'Day {day_int-1:02d}']['title']) if day_int > 1 else ""
        next_title = sanitize_filename(plan[f'Day {day_int+1:02d}']['title']) if day_int < 20 else ""
        prev_link = f"[[Day {day_int-1:02d} - {prev_title}|◀ Previous Day]]" if day_int > 1 else "*(First Day)*"
        next_link = f"[[Day {day_int+1:02d} - {next_title}|Next Day ▶]]" if day_int < 20 else "*(Exam Ready!)*"
        
        note_filename = f"{day_key} - {safe_note_title}.md"
        note_path = os.path.join(study_plan_dir, note_filename)
        
        note_content = f"""# {day_key}: {title}

**Navigation:** {prev_link} | [[00 - 20-Day Master Schedule|20-Day Master Schedule]] | {next_link}
**Exam Alignment:** {domain} • CompTIA Objective: **{objective}**

---

## 🎯 Day {day_int:02d} Goals
- [ ] Watch today's assigned Professor Messer YouTube videos ({len(v_indices)} videos).
- [ ] Read and internalize the linked deep-dive study notes below.
- [ ] Import and review today's Anki flashcard deck: `Anki Decks/Daily Decks/{tsv_filename}` ({len(cards)} cards).
- [ ] Answer the self-check recall questions at the bottom of this note.

---

## 📺 Professor Messer Video Modules for Today
{video_section}

---

## 📖 Core Study Material
Refer directly to the comprehensive study notes in your vault:
{note_links}

---

## 🗃️ Today's Anki Flashcards
- **File:** `Anki Decks/Daily Decks/{tsv_filename}`
- **Card Count:** {len(cards)} high-yield cards
- **Anki Tag Filter:** `tag:SY0-701::{day_num}`

### Flashcard Preview (Sample Questions):
{card_preview}

---

## 🧠 End-of-Day Quick Self-Check
1. *Can you explain today's core concepts without referring back to the notes?*
2. *Did you encounter any acronyms or ports today that need drilling? Check [[06 - Reference and Cheat Sheets/CompTIA Security+ SY0-701 Acronym Master List|Acronym Master List]].*
3. *Have you completed your Anki reviews for today?*
"""
        if os.path.exists(note_path):
            with open(note_path, "r", encoding="utf-8") as existing_f:
                if "Deep Dives" in existing_f.read():
                    pass  # Keep the rich custom hub notes (Day 01, Day 02, etc.)
                else:
                    with open(note_path, "w", encoding="utf-8") as nf:
                        nf.write(note_content)
        else:
            with open(note_path, "w", encoding="utf-8") as nf:
                nf.write(note_content)
            
    print("Generated 20 balanced daily study notes and 20 daily TSVs.")

    # Generate 00 - 20-Day Master Schedule.md
    schedule_md_path = os.path.join(study_plan_dir, "00 - 20-Day Master Schedule.md")
    completed_days = set()
    if os.path.exists(schedule_md_path):
        with open(schedule_md_path, "r", encoding="utf-8") as sf_exist:
            for line in sf_exist:
                m = re.search(r"\|\s*\[([xX])\]\s*\|\s*\[\[(Day \d+)", line)
                if m:
                    completed_days.add(m.group(2))

    rows = []
    idx_to_day = {}
    for day_key in day_keys:
        info = plan[day_key]
        day_num = day_key.replace(" ", "")
        safe_title = "".join(c for c in info["title"] if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")
        safe_note_title = sanitize_filename(info["title"])
        tsv_name = f"{day_num}_{safe_title}.tsv"
        v_indices = info["video_indices"]
        first_idx = v_indices[0]
        first_vid = v_by_idx[first_idx]
        first_url = f"https://www.youtube.com/watch?v={first_vid['id']}&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index={first_idx}"
        
        for vi in v_indices:
            idx_to_day[vi] = day_key
            
        status_box = "[x]" if day_key in completed_days else "[ ]"
        rows.append(
            f"| {status_box} | [[{day_key} - {safe_note_title}|{day_key}]] | **{info['title']}** | {len(v_indices)} vids | [▶️ Watch Videos]({first_url}) | `{len(info['cards'])} cards` | [TSV Deck](file:///d:/Vaults/CompTIA%20Security%2B%20SY0-701/Anki%20Decks/Daily%20Decks/{tsv_name}) |"
        )
        
    table_content = "\n".join(rows)
    
    master_schedule_content = f"""# 20-Day CompTIA Security+ (SY0-701) Balanced Study Schedule

This 20-day curriculum combines short, related syllabus topics into **balanced, high-retention daily modules**. Each day averages **40–50 minutes of video** (~5 to 7 videos), comprehensive vault notes, and an optimal **daily Anki flashcard deck** (~12–16 cards).

---

## 📊 Study Plan Summary
- **Total Duration:** 20 Days (3 Weeks)
- **Daily Time Commitment:** 45 - 60 minutes (Videos + Note Reading + Anki Review)
- **Total Course Videos:** 121 Videos (~15 hours runtime)
- **Master Flashcard Deck:** [[Anki Decks/CompTIA_Security_Plus_SY0-701_Master_Deck.tsv|CompTIA Security+ Master Deck]] ({len(master_cards_with_day_tags)} cards)
- **Daily Decks Location:** `Anki Decks/Daily Decks/`
- **Video Checklist:** [[00 - 20-Day Study Plan/Professor Messer SY0-701 Complete 121-Video Checklist|Complete 121-Video Playlist Checklist]]

---

## 🗓️ 20-Day Daily Roadmap

| Status | Day | Daily Topic | Videos | Video Link | Cards | Daily Anki TSV |
| :---: | :--- | :--- | :---: | :--- | :---: | :--- |
{table_content}

---

## 💡 How to Use This Plan
1. Open today's note (e.g., [[Day 01 - Security Controls, CIA Triad & Zero Trust]]).
2. Watch today's assigned Professor Messer video modules using the direct YouTube links.
3. Read the linked deep-dive Obsidian study notes.
4. Import today's `.tsv` file from `Anki Decks/Daily Decks/` into Anki and complete your spaced repetition reviews.
"""
    with open(schedule_md_path, "w", encoding="utf-8") as sf:
        sf.write(master_schedule_content)
    print("Generated 00 - 20-Day Master Schedule.md")

    # Update 121-Video Checklist with Day 01 .. Day 20 mappings
    checklist_path = os.path.join(study_plan_dir, "Professor Messer SY0-701 Complete 121-Video Checklist.md")
    completed_vids = set()
    if os.path.exists(checklist_path):
        with open(checklist_path, "r", encoding="utf-8") as cf_exist:
            for line in cf_exist:
                m = re.search(r"-\s*\[([xX])\]\s*\*\*#(\d+)\*\*", line)
                if m:
                    completed_vids.add(int(m.group(2)))

    cl_lines = [
        "# Professor Messer CompTIA Security+ (SY0-701) Complete 121-Video Checklist",
        "",
        "This document provides the **authoritative, itemized checklist of all 121 videos** in **Professor Messer's SY0-701 CompTIA Security+ YouTube Playlist**.",
        "Every single video below includes its **direct YouTube URL** (with playlist continuity), mapped to its corresponding **Study Day (20-Day Plan)**, **Obsidian Notes**, and **Daily Anki Decks**.",
        "",
        f"- **YouTube Playlist:** [Professor Messer CompTIA SY0-701 Security+ Training Course]({PLAYLIST_URL})",
        "- **Total Course Videos:** 121 Videos",
        "- **Study Schedule:** [[00 - 20-Day Master Schedule|20-Day Master Study Plan]]",
        "",
        "---",
        ""
    ]
    current_sec = None
    for idx in range(1, 122):
        v_data = v_by_idx[idx]
        title = v_data["title"]
        vid_id = v_data["id"]
        v_url = f"https://www.youtube.com/watch?v={vid_id}&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index={idx}"
        day_k = idx_to_day[idx]
        
        sec = "Section 0: Introduction"
        if " - 1." in title:
            sec = "Section 1: General Security Concepts (Domain 1)"
        elif " - 2." in title:
            sec = "Section 2: Threats, Vulnerabilities, and Mitigations (Domain 2)"
        elif " - 3." in title:
            sec = "Section 3: Security Architecture (Domain 3)"
        elif " - 4." in title:
            sec = "Section 4: Security Operations (Domain 4)"
        elif " - 5." in title:
            sec = "Section 5: Security Program Management and Oversight (Domain 5)"
            
        if sec != current_sec:
            current_sec = sec
            cl_lines.append(f"## 📺 {current_sec}\n")
            
        box = "[x]" if idx in completed_vids else "[ ]"
        cl_lines.append(f"- {box} **#{idx:03d}** – [{title}]({v_url}) `[{day_k}]`")
        
    with open(checklist_path, "w", encoding="utf-8") as cf:
        cf.write("\n".join(cl_lines) + "\n")
    print("Updated 121-video checklist for 20-day plan.")

    # Update Master TSV Deck
    master_tsv_path = os.path.join(BASE_DIR, "Anki Decks", "CompTIA_Security_Plus_SY0-701_Master_Deck.tsv")
    write_tsv(master_tsv_path, master_cards_with_day_tags)
    print(f"Updated Master TSV Deck with {len(master_cards_with_day_tags)} cards tagged Day01 to Day20.")

if __name__ == "__main__":
    main()
