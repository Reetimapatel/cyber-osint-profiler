import re

def validate_email(email):
    """ईमेल का फॉर्मेट चेक करने के लिए"""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def scan_email_footprint(email):
    """ईमेल का डिजिटल फुटप्रिंट और ब्रीच डेटा ढूंढने के लिए"""
    if not validate_email(email):
        return {"status": "error", "message": "Invalid email format!"}
    
    print(f"[+] Scanning databases for: {email}...")
    
    # मॉक रिस्पॉन्स (इसे हम Phase 2 में असली API से बदलेंगे)
    mock_data = {
        "status": "success",
        "email": email,
        "breaches_found": 3,
        "leaked_sources": ["Adobe (2013)", "LinkedIn (2016)", "Canva (2019)"],
        "possible_password_hint": "P@ss****123",
        "risk_score": 75
    }
    return mock_data
