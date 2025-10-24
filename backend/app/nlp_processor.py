# nlp_processor.py
import re
from typing import List, Dict
import spacy

# load small English model (download with `python -m spacy download en_core_web_sm`)
nlp = spacy.load("en_core_web_sm")

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
IP_RE = re.compile(r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b")
DOMAIN_RE = re.compile(r"\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}\b", re.I)
HASH_RE = re.compile(r"\b[a-fA-F0-9]{32,64}\b")

def extract_iocs(text: str, source: str = "unknown") -> List[Dict]:
    """
    Return list of IOC dicts: {type, value, confidence, extracted_from, detected_at}
    """
    found = []
    for rx, typ in [(EMAIL_RE, "email"), (IP_RE, "ip"), (DOMAIN_RE, "domain"), (HASH_RE, "hash")]:
        for m in rx.findall(text):
            found.append({
                "type": typ,
                "value": m,
                "confidence": 0.7,
                "extracted_from": source
            })
    return found
