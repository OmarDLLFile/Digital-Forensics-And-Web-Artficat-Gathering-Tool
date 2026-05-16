# core/threat_detector.py

from urllib.parse import urlparse


SUSPICIOUS_KEYWORDS = [

    "login",
    "verify",
    "secure",
    "update",
    "banking",
    "wallet",
    "crypto",
    "free",
    "gift",
    "bonus",
    "hack",
    "steamgift",
    "nitro"
]


SUSPICIOUS_TLDS = [

    ".ru",
    ".xyz",
    ".top",
    ".click",
    ".gq",
    ".tk"
]


KNOWN_BRANDS = [

    "google",
    "facebook",
    "microsoft",
    "paypal",
    "amazon",
    "steam",
    "discord"
]


def extract_domain(url):

    try:

        parsed = urlparse(url)

        return parsed.netloc.lower()

    except Exception:

        return "unknown"


def detect_typosquatting(domain):

    suspicious = [

        "g00gle",
        "faceb00k",
        "paypaI",
        "micr0soft",
        "arnazon"
    ]

    for item in suspicious:

        if item.lower() in domain:

            return True

    return False


def detect_suspicious(url):

    domain = extract_domain(url)

    risk_reasons = []

    for keyword in SUSPICIOUS_KEYWORDS:

        if keyword in url.lower():

            risk_reasons.append(
                f"Keyword: {keyword}"
            )

    for tld in SUSPICIOUS_TLDS:

        if domain.endswith(tld):

            risk_reasons.append(
                f"Suspicious TLD: {tld}"
            )

    if detect_typosquatting(domain):

        risk_reasons.append(
            "Typosquatting Detected"
        )

    if ".onion" in domain:

        risk_reasons.append(
            "TOR Domain"
        )
        
    return risk_reasons