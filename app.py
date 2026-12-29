import re
import streamlit as st

# (reason, pattern, points)
RULES = [
    ("Mentions OTP, PIN or CVV", r"\b(otp|pin|cvv)\b", 3),
    ("Creates urgency", r"\b(urgent|immediately|within \d+|today|expire[sd]?|blocked|suspended)\b", 2),
    ("Contains a link", r"(https?://|www\.|bit\.ly|tinyurl)", 2),
    ("Promises a prize or reward", r"\b(won|winner|prize|lottery|cashback|reward)\b", 2),
    ("Asks for KYC or verification", r"\b(kyc|verify|update your)\b", 2),
    ("Asks you to install an app or share your screen", r"\b(anydesk|teamviewer|apk|screen share)\b", 3),
    ("Asks you to pay or scan", r"\b(scan|qr|pay|processing fee|collect request)\b", 2),
    ("Threatens a penalty or action", r"\b(penalty|legal action|arrest|disconnected)\b", 2),
]

st.title("UPI Scam Message Checker")
message = st.text_area("Paste the message here")

if st.button("Check"):
    if not message.strip():
        st.info("Paste a message first.")
    else:
        found = [(reason, points) for reason, pattern, points in RULES
                 if re.search(pattern, message, re.IGNORECASE)]
        score = sum(points for _, points in found)

        if score >= 5:
            st.error("High risk")
        elif score >= 2:
            st.warning("Medium risk")
        else:
            st.success("Low risk (this does not guarantee it is safe)")

        for reason, _ in found:
            st.write("- " + reason)
