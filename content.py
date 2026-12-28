"""Site content shared across templates (nav, footer, home, services, industries)."""

FRAMEWORKS = ["NIST", "ISO/IEC 27001", "OWASP", "SANS", "OSSTMM"]

SERVICE_GROUPS = [
    {
        "id": "cyber-defense",
        "icon": "fa-shield-halved",
        "name": "Cyber Defense & Response",
        "summary": "Harden infrastructure, protect critical data and respond decisively when incidents occur.",
        "services": [
            {
                "id": "network-security",
                "icon": "fa-network-wired",
                "name": "Network Security",
                "summary": "Your network is the lifeline of your business. We secure it with comprehensive, layered protection against unauthorized access and evolving threats.",
                "includes": [
                    "Firewall implementation & management",
                    "Intrusion Detection & Prevention (IDS/IPS)",
                    "Data encryption in transit & at rest",
                    "Endpoint protection & unified management",
                    "Vulnerability assessment & penetration testing (VAPT)",
                    "VAPT using OWASP, NIST, SANS & OSSTMM methodologies",
                    "API security & access control",
                    "Incident response & forensic analysis",
                ],
                "deliverables": ["Network architecture review", "Prioritized remediation roadmap", "Hardened configuration baselines"],
            },
            {
                "id": "data-protection",
                "icon": "fa-database",
                "name": "Data Storage, Protection & Recovery",
                "summary": "A multi-layered approach that keeps your data stored safely, protected from threats, prevented from loss and recovered quickly when it matters.",
                "includes": [
                    "Cloud, on-premise & hybrid storage",
                    "Backup, replication & disaster recovery",
                    "Encryption & granular access control",
                    "Data Loss Prevention (DLP) solutions",
                    "User activity monitoring & system audits",
                    "Expert data recovery services, 24/7",
                ],
                "deliverables": ["Data classification & flow map", "Backup and recovery plan", "Recovery objectives (RPO/RTO)"],
            },
            {
                "id": "dfir",
                "icon": "fa-user-secret",
                "name": "Digital Forensics & Incident Response",
                "summary": "When an incident occurs, you don't have to navigate the chaos alone. Our DFIR team acts swiftly to investigate, contain and recover.",
                "includes": [
                    "Digital evidence collection & analysis",
                    "Data recovery from compromised systems",
                    "Threat containment & eradication",
                    "Root cause identification",
                    "System recovery & defense hardening",
                    "Legal-grade forensic documentation",
                ],
                "deliverables": ["Incident timeline & root cause report", "Containment and recovery actions", "Lessons-learned briefing"],
            },
        ],
    },
    {
        "id": "application-security",
        "icon": "fa-code",
        "name": "Application & Product Security",
        "summary": "Build security into every release, from code review and testing to runtime protection.",
        "services": [
            {
                "id": "web-app-security",
                "icon": "fa-globe",
                "name": "Web Application Security",
                "summary": "Protect web applications throughout their lifecycle with comprehensive security measures, from development to deployment and beyond.",
                "includes": [
                    "Vulnerability scanning & penetration testing",
                    "Secure coding practices & code review",
                    "Web Application Firewall (WAF) deployment",
                    "Runtime Application Self-Protection (RASP)",
                    "Incident response & recovery",
                    "Compliance with industry regulations & data privacy",
                ],
                "deliverables": ["Findings rated by severity", "Developer-ready fix guidance", "Retest and verification"],
            },
            {
                "id": "mobile-app-security",
                "icon": "fa-mobile-screen-button",
                "name": "Mobile Application Security",
                "summary": "Safeguard your users' data and trust with proactive mobile security across Android and iOS.",
                "includes": [
                    "Static and dynamic code analysis",
                    "Mobile penetration testing",
                    "Data encryption & secure storage",
                    "Secure coding guidance for developers",
                    "Jailbreak & root detection",
                    "Runtime Application Self-Protection (RASP)",
                    "Threat intelligence & compliance support",
                ],
                "deliverables": ["Android and iOS test reports", "Secure storage review", "Remediation guidance"],
            },
            {
                "id": "blockchain-security",
                "icon": "fa-cubes",
                "name": "Blockchain Security",
                "summary": "Build and maintain a robust, trustworthy blockchain environment that protects assets, transactions and stakeholder confidence.",
                "includes": [
                    "Smart contract audits",
                    "Blockchain penetration testing",
                    "Node security hardening",
                    "Consensus mechanism analysis",
                    "Cryptographic protocol validation",
                    "Threat monitoring & incident response",
                    "Security awareness training",
                ],
                "deliverables": ["Smart contract audit report", "Node hardening checklist", "Risk summary for stakeholders"],
            },
        ],
    },
    {
        "id": "infrastructure-security",
        "icon": "fa-tower-cell",
        "name": "Critical & Connected Infrastructure",
        "summary": "Secure the devices, networks and physical assets that keep essential services running.",
        "services": [
            {
                "id": "iot-security",
                "icon": "fa-microchip",
                "name": "IoT Security",
                "summary": "Protect connected devices, networks and data across your IoT environment from unauthorized access and misuse.",
                "includes": [
                    "Device hardening & identity management",
                    "IoT network security & firewalls",
                    "Data encryption for IoT devices",
                    "Continuous threat monitoring",
                    "Vulnerability management & patching",
                    "Penetration testing",
                    "Incident response & compliance support",
                ],
                "deliverables": ["Device inventory & risk register", "Segmentation design", "Patch and monitoring plan"],
            },
            {
                "id": "telecom-security",
                "icon": "fa-tower-broadcast",
                "name": "Telecom Security",
                "summary": "End-to-end telecom security that protects networks, endpoints, applications and customer data in an interconnected world.",
                "includes": [
                    "Firewall & intrusion detection systems",
                    "Encrypted communication protocols",
                    "Mobile & endpoint security",
                    "Identity & access management",
                    "API security & activity monitoring",
                    "Incident response & forensic analysis",
                    "Regulatory compliance support",
                ],
                "deliverables": ["Core and edge security review", "Access control model", "Compliance gap analysis"],
            },
            {
                "id": "atm-security",
                "icon": "fa-money-check-dollar",
                "name": "ATM Security",
                "summary": "Comprehensive ATM protection combining physical and cyber security to safeguard customers, cash and reputation.",
                "includes": [
                    "Robust physical enclosures & surveillance",
                    "Alarm systems & cash-in-transit protection",
                    "Firewalls & intrusion detection",
                    "Data encryption & secure transactions",
                    "24/7 real-time monitoring",
                    "Fraud prevention & compliance",
                ],
                "deliverables": ["Physical and logical risk assessment", "Fleet hardening standard", "Monitoring and alerting setup"],
            },
            {
                "id": "asset-tracking",
                "icon": "fa-location-crosshairs",
                "name": "Asset Tracking & Surveillance",
                "summary": "Real-time visibility and security for physical and digital assets across construction, logistics, healthcare, retail and more.",
                "includes": [
                    "Real-time GPS & RFID asset tracking",
                    "Data analytics & movement reporting",
                    "Geofencing & instant alerts",
                    "High-definition CCTV video surveillance",
                    "Access control (keycard & biometric)",
                    "Customized solutions by industry",
                ],
                "deliverables": ["Site survey & coverage design", "Deployed tracking and CCTV", "Operator training"],
            },
        ],
    },
    {
        "id": "advisory",
        "icon": "fa-chess-knight",
        "name": "Advisory & Capacity Building",
        "summary": "Strategy, governance and training that strengthen your organization from the inside.",
        "services": [
            {
                "id": "training",
                "icon": "fa-user-graduate",
                "name": "Cybersecurity Capacity Building & Training",
                "summary": "Build your organization's immune system against cyberattacks with capacity building programs tailored to corporates of every size.",
                "includes": [
                    "Current security posture assessment",
                    "Customized cybersecurity strategy",
                    "Employee security awareness programs",
                    "Technology selection & implementation",
                    "Ongoing support & improvement",
                    "Risk reduction & compliance guidance",
                ],
                "deliverables": ["Security posture baseline", "Role-based training program", "Awareness progress reporting"],
            },
            {
                "id": "tech-consultancy",
                "icon": "fa-compass",
                "name": "Technology Consultancy",
                "summary": "Navigate a changing technology landscape with confidence. We bridge the gap between your vision and reality with expert strategic guidance.",
                "includes": [
                    "Technology strategy & roadmap planning",
                    "Expertise across software, AI & security",
                    "Bespoke solutions for your specific needs",
                    "Implementation & deployment support",
                    "Performance monitoring & optimization",
                    "Ongoing partnership for long-term value",
                ],
                "deliverables": ["Current-state assessment", "Technology roadmap", "Implementation plan"],
            },
        ],
    },
    {
        "id": "engineering",
        "icon": "fa-laptop-code",
        "name": "Engineering & Technology Solutions",
        "summary": "Secure-by-design software and dependable technology delivery, end to end.",
        "services": [
            {
                "id": "software-development",
                "icon": "fa-code-branch",
                "name": "Software Development",
                "summary": "Tailor-made software aligned with your business processes and growth goals, covering the full software development life cycle (SDLC).",
                "includes": [
                    "Custom software development",
                    "Mobile apps for iOS & Android",
                    "Web application development",
                    "Enterprise application development",
                    "Software maintenance & support",
                    "Quality assurance (QA) & testing",
                    "UI/UX design",
                    "DevOps services & CI/CD automation",
                ],
                "deliverables": ["Product requirements & design", "Tested, documented releases", "Support and maintenance plan"],
            },
            {
                "id": "tech-supply",
                "icon": "fa-server",
                "name": "Supply of Tech Products & Solutions",
                "summary": "Seamless technology delivery, from procurement to deployment, minimizing downtime and maximizing value.",
                "includes": [
                    "Hardware & software procurement",
                    "Deployment & system integration",
                    "Cloud migrations & ongoing management",
                    "Network & security solution rollouts",
                    "Team training on new technologies",
                    "Ongoing support & maintenance plans",
                ],
                "deliverables": ["Solution design & bill of materials", "Installed, integrated systems", "Handover and training"],
            },
        ],
    },
]

# Contact-form inquiry type each service's "Discuss" link preselects.
_SERVICE_TOPICS = {
    "dfir": "incident",
    "training": "training",
    "tech-consultancy": "consulting",
    "software-development": "software",
    "tech-supply": "products",
}
for _g in SERVICE_GROUPS:
    for _s in _g["services"]:
        _s["topic"] = _SERVICE_TOPICS.get(_s["id"], "cybersecurity")

SERVICE_COUNT = sum(len(g["services"]) for g in SERVICE_GROUPS)
SERVICES_BY_ID = {s["id"]: s for g in SERVICE_GROUPS for s in g["services"]}

INDUSTRIES = [
    {
        "id": "finance", "icon": "fa-building-columns", "name": "Finance & Banking",
        "tagline": "Secure transactions, compliance and fraud prevention.",
        "risks": ["Account takeover and payment fraud", "ATM and card skimming attacks", "Regulatory and audit pressure"],
        "services": ["network-security", "atm-security", "web-app-security", "dfir"],
    },
    {
        "id": "it", "icon": "fa-laptop-code", "name": "Information Technology",
        "tagline": "Infrastructure security, DevSecOps and tech solutions.",
        "risks": ["Exposed cloud and network services", "Compromised credentials and access", "Insecure deployment pipelines"],
        "services": ["network-security", "software-development", "tech-supply"],
    },
    {
        "id": "ecommerce", "icon": "fa-cart-shopping", "name": "E-Commerce",
        "tagline": "Transaction security, fraud prevention and customer trust.",
        "risks": ["Checkout and payment tampering", "Customer data breaches", "Bot-driven fraud and abuse"],
        "services": ["web-app-security", "mobile-app-security", "data-protection"],
    },
    {
        "id": "healthcare", "icon": "fa-heart-pulse", "name": "Healthcare",
        "tagline": "Patient data protection and system integrity.",
        "risks": ["Ransomware disrupting care", "Unauthorized access to patient records", "Vulnerable connected medical devices"],
        "services": ["data-protection", "iot-security", "dfir"],
    },
    {
        "id": "telecom", "icon": "fa-tower-broadcast", "name": "Telecommunications",
        "tagline": "Network security and communication protection.",
        "risks": ["Signalling and core network abuse", "SIM swap and subscriber fraud", "Insecure partner APIs"],
        "services": ["telecom-security", "network-security", "mobile-app-security"],
    },
    {
        "id": "government", "icon": "fa-landmark", "name": "Government & Public Sector",
        "tagline": "National infrastructure and data sovereignty.",
        "risks": ["Targeted intrusion and espionage", "Disruption of citizen services", "Legacy systems and skills gaps"],
        "services": ["network-security", "training", "tech-consultancy", "dfir"],
    },
    {
        "id": "manufacturing", "icon": "fa-industry", "name": "Manufacturing & Industrial",
        "tagline": "OT/ICS security and operational continuity.",
        "risks": ["Production downtime from cyberattacks", "Unsegmented OT and IT networks", "Supply chain compromise"],
        "services": ["iot-security", "network-security", "asset-tracking"],
    },
    {
        "id": "energy", "icon": "fa-bolt", "name": "Energy & Utilities",
        "tagline": "Critical infrastructure security and resilience.",
        "risks": ["Attacks on control systems", "Remote site and field device exposure", "Physical asset theft and sabotage"],
        "services": ["iot-security", "asset-tracking", "network-security"],
    },
    {
        "id": "technology", "icon": "fa-code-branch", "name": "Technology & Software",
        "tagline": "Secure SDLC, product security and DevSecOps.",
        "risks": ["Vulnerabilities shipped to customers", "Leaked secrets in code", "Third-party dependency risk"],
        "services": ["software-development", "web-app-security", "mobile-app-security"],
    },
    {
        "id": "education", "icon": "fa-graduation-cap", "name": "Education",
        "tagline": "Secure learning environments and data privacy.",
        "risks": ["Phishing targeting staff and students", "Exposure of student records", "Open campus networks"],
        "services": ["training", "network-security", "data-protection"],
    },
    {
        "id": "professional-services", "icon": "fa-briefcase", "name": "Professional Services",
        "tagline": "Client data security and regulatory compliance.",
        "risks": ["Business email compromise", "Confidential client data leaks", "Unmanaged remote devices"],
        "services": ["data-protection", "training", "network-security"],
    },
    {
        "id": "logistics", "icon": "fa-truck-fast", "name": "Transportation & Logistics",
        "tagline": "Fleet tracking, asset security and supply chain protection.",
        "risks": ["Cargo and fleet theft", "Disrupted tracking and dispatch systems", "Supplier and partner compromise"],
        "services": ["asset-tracking", "iot-security", "software-development"],
    },
]

CONTACT_EMAIL = "info.eclipseinc@gmail.com"
LOCATION = "Juba, South Sudan"

INQUIRY_TYPES = [
    ("general", "General inquiry"),
    ("incident", "Security incident – urgent"),
    ("cybersecurity", "Cybersecurity services"),
    ("software", "Software development"),
    ("training", "Training & capacity building"),
    ("consulting", "Technology consultancy"),
    ("products", "Tech products & solutions"),
    ("partnership", "Partnership"),
]
