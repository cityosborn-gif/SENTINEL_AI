
SECURITY_HEADERS = {
    "strict-transport-security": (
        "High",
        "Use HTTPS and configure an appropriate HSTS policy."
    ),
    "content-security-policy": (
        "High",
        "Add a Content Security Policy suited to your application."
    ),
    "x-content-type-options": (
        "Medium",
        "Set X-Content-Type-Options: nosniff."
    ),
    "x-frame-options": (
        "Medium",
        "Set X-Frame-Options: DENY or use CSP frame-ancestors."
    ),
    "referrer-policy": (
        "Low",
        "Set a deliberate Referrer-Policy."
    ),
    "permissions-policy": (
        "Low",
        "Restrict browser features your application does not need."
    ),
}

def analyze_headers(raw_text):
    parsed = {}

    for line in raw_text.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            parsed[key.strip().lower()] = value.strip()

    findings = []

    for header, (severity, advice) in SECURITY_HEADERS.items():
        present = header in parsed

        findings.append({
            "header": header,
            "present": present,
            "severity": severity if not present else "Info",
            "value": parsed.get(header, ""),
            "advice": (
                "Present. Review the value for suitability."
                if present else advice
            ),
        })

    score = round(
        sum(1 for item in findings if item["present"])
        / len(findings) * 100
    )

    return {
        "findings": findings,
        "score": score,
        "count": len(parsed),
    }


import re


def analyze_log_text(content):
    from collections import Counter

    patterns = {
        "Failed authentication": re.compile(
            r"failed password|authentication failed|login failed|invalid password",
            re.I
        ),
        "Access denied": re.compile(
            r"403 forbidden|access denied|permission denied",
            re.I
        ),
        "Server errors": re.compile(
            r"\b500\b|\b502\b|\b503\b|\b504\b"
        ),
        "Suspicious input markers": re.compile(
            r"union\s+select|<script|/etc/passwd|\.\./",
            re.I
        ),
    }

    lines = content.splitlines()
    matches = []
    counts = Counter()

    for number, line in enumerate(lines, start=1):
        for label, pattern in patterns.items():
            if pattern.search(line):
                counts[label] += 1

                matches.append({
                    "line": number,
                    "category": label,
                    "sample": line[:220],
                })

                break

    return {
        "total_lines": len(lines),
        "counts": dict(counts),
        "matches": matches[:100],
    }
