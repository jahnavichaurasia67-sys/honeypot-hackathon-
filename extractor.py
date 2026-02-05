import re 
def extract_intelligence(text):
    return {
        "upi_ids":
re.findall(r'\b[w.-]+@[\w.-]+\b', text), "urls":
re.findall(r'https?://\S+', text), "bank_accounts":
re.findall(r'\b\d{9,18}\b', text)
    }