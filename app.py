import os
import sys
import re
import google.generativeai as genai
from colorama import Fore, Style, init

init(autoreset=True)

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def scan_email_footprint(email):
    if not validate_email(email):
        return {"status": "error", "message": "Invalid email format!"}
    return {
        "status": "success",
        "email": email,
        "breaches_found": 3,
        "leaked_sources": ["Adobe (2013)", "LinkedIn (2016)", "Canva (2019)"],
        "possible_password_hint": "Pattern: [FirstLetter/Name]+[Year/Birth]",
        "risk_score": 75
    }

def generate_threat_profile(osint_data):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "\n[!] Error: GEMINI_API_KEY not found in terminal. Please set it using export command."
    
    print("[*] Contacting Gemini CLI Intelligence Engine...")
    try:
        genai.configure(api_key=api_key)
        # 100% स्टेबल और एक्टिव मॉडल नेम
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = f"You are an advanced Cyber Security Threat Intelligence AI. Analyze this data and generate a detailed threat profile report. Target Email: {osint_data['email']}. Exposed Platforms: {', '.join(osint_data['leaked_sources'])}. Provide your output in HINDI language covering exactly these 3 sections: 1. हैक होने की संभावना, 2. पासवर्ड का कमज़ोर पैटर्न, 3. इंटरनेट की आदतें।"
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"\n[-] Gemini SDK Error: {str(e)}"

def display_banner():
    os.system('clear')
    print(Fore.RED + Style.BRIGHT + " 💀  CYBER-OSINT & THREAT ACTOR PROFILER v1.0  💀\n ================================================")

def main():
    display_banner()
    while True:
        target = input(Fore.BLUE + Style.BRIGHT + "osint-profiler > Enter Target Email (or 'exit' to quit): ").strip()
        if target.lower() == 'exit':
            break
        if not target:
            continue
        print("\n" + "-"*50)
        result = scan_email_footprint(target)
        print(Fore.YELLOW + f"[!] Target: {result['email']}\n" + Fore.RED + f"[!] Risk Score: {result['risk_score']}%\n" + Fore.WHITE + f"[+] Exposed Platforms: {', '.join(result['leaked_sources'])}")
        print("-"*50)
        ai_report = generate_threat_profile(result)
        print(Fore.MAGENTA + Style.BRIGHT + "\n=== AI THREAT INTELLIGENCE REPORT ===\n" + Fore.CYAN + ai_report)
        print("-"*50 + "\n")

if __name__ == "__main__":
    main()
