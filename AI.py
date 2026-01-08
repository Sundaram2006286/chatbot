# ==========================================
# Agentic AI-Powered Cybersecurity Chatbot
# Hackathon Ready | Single-File Prototype
# ==========================================

import streamlit as st
import requests
import whois
import re

# ===================== CONFIG =====================
VIRUSTOTAL_API_KEY = "PASTE_YOUR_VIRUSTOTAL_API_KEY_HERE"

# ===================== UI =====================
st.set_page_config(page_title="Cybersecurity AI Chatbot", page_icon="🔐")
st.title("🔐 Agentic AI-Powered Cybersecurity Chatbot")
st.write("Ask about phishing links, malware, ransomware, or cybersecurity best practices.")

# ===================== HELPERS =====================
def detect_intent(query):
    q = query.lower()
    if re.search(r"https?://", q):
        return "phishing"
    elif "ransomware" in q or "malware" in q or "virus" in q:
        return "incident"
    elif "secure code" in q or "sql injection" in q or "xss" in q:
        return "secure_coding"
    else:
        return "awareness"

# ===================== VIRUSTOTAL =====================
def check_url_virustotal(url):
    headers = {"x-apikey": VIRUSTOTAL_API_KEY}
    data = {"url": url}
    response = requests.post(
        "https://www.virustotal.com/api/v3/urls",
        headers=headers,
        data=data
    )
    if response.status_code != 200:
        return None
    return response.json()

# ===================== WHOIS =====================
def get_whois(url):
    try:
        domain = url.replace("https://", "").replace("http://", "").split("/")[0]
        w = whois.whois(domain)
        return w.creation_date, w.registrar
    except:
        return None, None

# ===================== RESPONSES =====================
def phishing_response(url):
    vt = check_url_virustotal(url)
    created, registrar = get_whois(url)

    if vt and "data" in vt:
        stats = vt["data"]["attributes"]["last_analysis_stats"]
        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)
    else:
        malicious, suspicious = 0, 0

    risk = "HIGH" if malicious > 0 else "MEDIUM" if suspicious > 0 else "LOW"

    return f"""
### 🚨 Phishing & URL Risk Analysis

**🔗 URL:** {url}

**📊 VirusTotal Results:**  
- Malicious detections: {malicious}  
- Suspicious detections: {suspicious}

**🌐 Domain Info:**  
- Creation Date: {created}  
- Registrar: {registrar}

### ⚠️ Risk Level: **{risk}**

### ❓ Why This Matters
- Malicious or newly created domains are often used for phishing and scams.
- Suspicious links can steal credentials or install malware.

### ✅ Recommended Actions
- Do NOT click or enter credentials
- Verify sender identity
- Report the link to your IT/SOC team
"""


def incident_response():
    return """
### 🛑 Malware / Ransomware Incident Response

**Immediate Steps:**
1. Disconnect from the internet
2. Isolate the infected system
3. Run antivirus or endpoint protection
4. Change all passwords
5. Restore from clean backups

**Why This Works:**
- Prevents lateral movement
- Limits data encryption or theft

**Next Action:**
Contact IT/SOC or a cybersecurity professional immediately.
"""


def secure_coding_response():
    return """
### 🔒 Secure Coding Best Practices

**Key Guidelines:**
- Validate and sanitize all inputs
- Use parameterized queries (prevent SQL injection)
- Avoid hard-coded secrets
- Implement proper authentication & authorization
- Regularly update dependencies

**Why It Matters:**
Most cyberattacks exploit insecure code and misconfigurations.
"""


def awareness_response():
    return """
### 🛡️ Cybersecurity Awareness Tips

- Never click unknown links
- Enable two-factor authentication (2FA)
- Use strong, unique passwords
- Keep systems and apps updated
- Beware of urgent or threatening messages

**Stay alert. Stay secure.**
"""

# ===================== MAIN =====================
user_input = st.text_input("💬 Enter your question or paste a URL")

if user_input:
    intent = detect_intent(user_input)

    if intent == "phishing":
        st.markdown(phishing_response(user_input))
    elif intent == "incident":
        st.markdown(incident_response())
    elif intent == "secure_coding":
        st.markdown(secure_coding_response())
    else:
        st.markdown(awareness_response())

st.markdown("---")
st.caption("Built for Hackathon Demo | Agentic AI Cybersecurity Assistant")


