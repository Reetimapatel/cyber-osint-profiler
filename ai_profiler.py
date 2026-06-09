import requests
import json

def generate_threat_profile(osint_data):
    """बिना किसी टर्मिनल एनवायरनमेंट के सीधे फिक्स्ड की (Key) से रन करना"""
    
    # हमने आपकी नई चाबी को सीधे यहाँ फिक्स कर दिया है ताकि टर्मिनल का कोई कैशे इसे न बिगाड़ सके
    api_key = "AQ.Ab8RN6JdQYrY6eHcidwOg9nAbZzqGH_8wHVBpL7F-bj_Xd9RbW"

    print("[*] Accessing Live Google Gemini API Endpoint via Fixed Request...")
    
    url = f"https://googleapis.com{api_key}"
    headers = {'Content-Type': 'application/json'}
    
    prompt = f"""
    You are an advanced Cyber Security Threat Intelligence AI. Analyze the following passive OSINT reconnaissance data and generate a detailed threat profile report.
    
    Target Data:
    - Email: {osint_data['email']}
    - Total Breaches Found: {osint_data['breaches_found']}
    - Exposed Platforms: {', '.join(osint_data['leaked_sources'])}
    - Password Security Status: {osint_data['possible_password_hint']}
    - Initial Risk Score: {osint_data['risk_score']}%
    
    Provide your output in HINDI language (using clear headers/bullet points) covering exactly these 3 sections:
    1. हैक होने की संभावना (Percent Chance of being hacked based on footprint)
    2. पासवर्ड का कमज़ोर पैटर्न (Analysis of their password habits)
    3. इंटरनेट की आदतें और साइकोलॉजिकल प्रोफाइल (Psychological profiling based on exposed sites)
    
    Keep the tone professional, sharp, and secure.
    """
    
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=15)
        
        if response.status_code == 200:
            response_json = response.json()
            ai_text = response_json['candidates'][0]['content']['parts'][0]['text']
            return ai_text
        else:
            return f"\n[-] API Error ({response.status_code}): {response.text}"
            
    except Exception as e:
        return f"\n[-] Connection Failed: {str(e)}"
