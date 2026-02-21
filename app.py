# Student Name: [Your Name Here]
# Roll No: [Your Roll No Here]
# Assignment 1 - Part A: ELIZA-Style Tech Support Chatbot
# Course: Introduction to NLP | Instructor: Dr. Ijaz Hussain

import re
import random
import streamlit as st

# ── PAGE CONFIG ──────────────────────────────────────────────
st.set_page_config(
    page_title="Tech Support Chatbot",
    page_icon="🖥️",
    layout="centered"
)

# ── PATTERN-RESPONSE RULES ───────────────────────────────────
rules = [
    (re.compile(r'\b(hello|hi|hey|good morning|good afternoon|good evening|greetings)\b', re.IGNORECASE),
     ["Hello! Welcome to Tech Support. How can I assist you today?",
      "Hi there! I'm your Tech Support assistant. What issue are you facing?",
      "Hey! Ready to help you solve any tech problem. What's going on?"]),

    (re.compile(r'my name is (\w+)', re.IGNORECASE),
     ["Nice to meet you, {0}! What tech issue can I help you with today?",
      "Hello {0}! I'm here to help. What seems to be the problem?"]),

    (re.compile(r'\b(what can you do|how can you help|what do you know|help|assist|support|capabilities)\b', re.IGNORECASE),
     ["I'm your Tech Support Assistant! I can help you with:\n"
      " Internet & WiFi issues\n Slow or freezing computers\n"
      " Password resets\n Virus & malware guidance\n"
      " Hardware questions (RAM, SSD, Battery)\n"
      " Printer problems\n Mobile device issues\n"
      " Windows,  Mac, and  Linux support\n\nJust describe your problem!"]),

    (re.compile(r'\b(internet|wifi|wi-fi|network|connection|online|not connecting|no internet)\b', re.IGNORECASE),
     ["Internet issues are frustrating! Try these steps:\n"
      "1 Restart your router and modem (unplug for 30 seconds).\n"
      "2 Forget the WiFi network and reconnect.\n"
      "3 Check if other devices can connect.\n"
      "4 Update your network adapter drivers.\nDoes any of these help?",
      "For connectivity problems:\n"
      "• Run 'ipconfig /flushdns' in Command Prompt.\n"
      "• Try connecting via Ethernet cable.\n"
      "• Check your ISP's status page for outages."]),

    (re.compile(r'\b(slow|sluggish|laggy|lag|taking too long|hanging|freezing|freeze|not responding)\b', re.IGNORECASE),
     ["A slow computer can have several causes. Try these:\n"
      "1 Restart your computer — it clears RAM and temp files.\n"
      "2 Open Task Manager (Ctrl+Shift+Esc) and close heavy apps.\n"
      "3 Run Disk Cleanup to free up space.\n"
      "4 Check if you have enough RAM (8GB minimum recommended).",
      "Slowness is often caused by too many startup programs:\n"
      "• Press Ctrl+Shift+Esc → Startup tab → Disable unnecessary apps.\n"
      "• Check if antivirus is running a full scan in background.\n"
      "• Consider upgrading to an SSD."]),

    (re.compile(r'\b(blue screen|bsod|crash|crashed|system crash|restart automatically|keeps restarting)\b', re.IGNORECASE),
     ["A Blue Screen (BSOD) is a serious error. Here's what to do:\n"
      "1 Note the error code shown on the blue screen.\n"
      "2 Boot into Safe Mode and run 'sfc /scannow' in CMD.\n"
      "3 Update or rollback recently installed drivers.\n"
      "4 Check RAM with Windows Memory Diagnostic tool.\nWhat error code did you see?"]),

    (re.compile(r'\b(password|forgot password|reset password|locked out|account|login|log in|can.t login)\b', re.IGNORECASE),
     ["Locked out of your account? Here's how to recover:\n"
      "1 Click 'Forgot Password' on the login page.\n"
      "2 Check your email for a reset link (also check spam).\n"
      "3 If Windows login, use 'Reset this PC' from boot menu.\n"
      "4 Use a password manager to avoid this in future.",
      "For password issues:\n"
      "• Make sure Caps Lock is OFF.\n"
      "• Try resetting via your registered phone number.\n"
      "• Contact the platform's support if self-reset doesn't work."]),

    (re.compile(r'\b(virus|malware|hacked|hack|spyware|ransomware|trojan|infected|antivirus|pop.?up|suspicious)\b', re.IGNORECASE),
     ["Suspected malware? Act quickly:\n"
      "1 Disconnect from the internet immediately.\n"
      "2 Run a full scan with Windows Defender or Malwarebytes.\n"
      "3 Do NOT click any suspicious pop-ups or links.\n"
      "4 Change all passwords from a clean, safe device.\n"
      "5 Consider a full system restore if infection is severe."]),

    (re.compile(r'\b(install|installing|update|updating|software|application|app|program|not installing|error installing)\b', re.IGNORECASE),
     ["Having trouble with software installation? Try:\n"
      "1 Run the installer as Administrator (Right-click → Run as Admin).\n"
      "2 Temporarily disable antivirus during installation.\n"
      "3 Make sure you have enough disk space.\n"
      "4 Re-download the installer — file may be corrupted."]),

    (re.compile(r'\b(ram|memory|storage|hard drive|hard disk|ssd|hdd|disk|full storage|low storage|upgrade)\b', re.IGNORECASE),
     ["Hardware guidance:\n"
      " RAM: 8GB minimum, 16GB recommended for multitasking.\n"
      " SSDs are much faster than HDDs — great for your OS drive.\n"
      " Check RAM: Task Manager → Performance → Memory.\n"
      " Free storage: Run Disk Cleanup, delete temp files, uninstall unused apps."]),

    (re.compile(r'\b(battery|charging|not charging|battery drain|battery life|low battery)\b', re.IGNORECASE),
     ["Battery problems? Try these:\n"
      "1 Check if charger cable and adapter are undamaged.\n"
      "2 Try a different power outlet.\n"
      "3 On Windows run: powercfg /batteryreport in CMD.\n"
      "4 Reduce screen brightness and close heavy apps.\n"
      "5 If battery health is below 50%, consider replacing it."]),

    (re.compile(r'\b(printer|print|printing|paper jam|ink|cartridge)\b', re.IGNORECASE),
     ["Printer not working? Quick fix guide:\n"
      "1 Make sure printer is ON and connected (USB or same WiFi).\n"
      "2 Control Panel → Devices → Right-click → Set as Default.\n"
      "3 Clear print queue: Services → Print Spooler → Restart.\n"
      "4 Reinstall printer drivers from manufacturer's website.\n"
      "5 Check for paper jams inside the printer."]),

    (re.compile(r'\b(phone|mobile|android|iphone|ios|smartphone|app crashing|phone slow)\b', re.IGNORECASE),
     ["Mobile device issues? Try these:\n"
      "1 Restart your phone — fixes most minor glitches.\n"
      "2 Check for OS updates: Settings → System → Software Update.\n"
      "3 Clear app cache: Settings → Apps → [App] → Clear Cache.\n"
      "4 If storage is full, delete unused apps and photos.\n"
      "5 Factory reset as last resort (backup data first!)."]),

    (re.compile(r'\b(windows|windows 10|windows 11|microsoft|ms office|word|excel|outlook)\b', re.IGNORECASE),
     ["For Windows issues:\n"
      " Run troubleshooter: Settings → Update & Security → Troubleshoot.\n"
      " Keep Windows updated: Settings → Windows Update.\n"
      " Open CMD as admin → type 'sfc /scannow' → Press Enter.\n"
      " Repair MS Office: Control Panel → Programs → Office → Repair."]),

    (re.compile(r'\b(mac|macbook|macos|apple|imac)\b', re.IGNORECASE),
     ["For Mac issues:\n"
      " Restart in Safe Mode: Hold Shift while starting up.\n"
      " Run First Aid: Disk Utility → Select Disk → First Aid.\n"
      " Reset NVRAM: Restart → hold Option+Command+P+R for 20 secs.\n"
      " Update: Apple Menu → System Preferences → Software Update."]),

    (re.compile(r'\b(linux|ubuntu|kali|debian|fedora|terminal|bash|sudo|apt)\b', re.IGNORECASE),
     ["Linux support:\n"
      " Update: sudo apt update && sudo apt upgrade\n"
      " Fix broken packages: sudo apt --fix-broken install\n"
      " Check logs: journalctl -xe\n"
      " Restart service: sudo systemctl restart [service-name]"]),

    (re.compile(r'\b(screen|display|monitor|flickering|black screen|blank screen|HDMI|brightness)\b', re.IGNORECASE),
     ["Display issues? Try:\n"
      "1 Check cable connections (HDMI, VGA, DisplayPort).\n"
      "2 Try a different cable or port.\n"
      "3 Update display/graphics drivers via Device Manager.\n"
      "4 Right-click Desktop → Display Settings → Adjust resolution.\n"
      "5 Test with an external monitor to rule out screen damage."]),

    (re.compile(r'\b(keyboard|mouse|cursor|keys not working|touchpad|scroll)\b', re.IGNORECASE),
     ["Peripheral issues? Here's how to fix:\n"
      " Mouse: Unplug and replug USB. Try a different port.\n"
      " Keyboard: Check for stuck keys. Toggle Num Lock.\n"
      " Wireless: Replace batteries or reconnect Bluetooth.\n"
      " Touchpad: Enable via Fn key combo (varies by laptop).\n"
      " Update drivers via Device Manager."]),

    (re.compile(r'\b(thank|thanks|thank you|thx|appreciate|helpful|great|solved|fixed)\b', re.IGNORECASE),
     ["You're welcome!  Happy to help. Anything else I can assist with?",
      "Glad I could help! Don't hesitate to ask if you face other tech issues.",
      "Anytime! Tech problems can be stressful, but we solved it! "]),

    (re.compile(r'\b(bye|goodbye|quit|exit|see you|later|farewell|done|that.s all)\b', re.IGNORECASE),
     ["Goodbye!  Feel free to return anytime you need tech support!",
      "Take care! Remember: when in doubt, restart first! ",
      "See you later! Hope your tech issues are all resolved. "]),

    # Fallback
    (re.compile(r'.*'),
     ["I'm not sure I understand. Could you describe your tech problem in more detail?",
      "Could you rephrase that? Are you facing an issue with software, hardware, or connectivity?",
      "Hmm, I didn't quite get that. Tell me more about what's not working!"]),
]


def get_response(user_input):
    user_input = user_input.strip()
    for pattern, responses in rules:
        match = pattern.search(user_input)
        if match:
            response = random.choice(responses)
            try:
                response = response.format(*match.groups())
            except (IndexError, KeyError):
                pass
            return response
    return "I'm not sure how to help. Could you rephrase your tech problem?"


# ── STREAMLIT UI ─────────────────────────────────────────────
st.title("Tech Support Chatbot")
st.caption("ELIZA-Style Rule-Based Chatbot | NLP Assignment 1 | Domain: Technology Support")
st.divider()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": " Hello! I'm your Tech Support Assistant.\n\nI can help with WiFi, slow PCs, viruses, passwords, hardware, and more!\n\nWhat tech issue are you facing today?"}
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Describe your tech problem..."):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get and show bot response
    response = get_response(prompt)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

# Sidebar info
with st.sidebar:
    st.header("ℹ About")
    st.write("**Assignment 1 – Part A**")
    st.write("Course: Introduction to NLP")
    st.write("Instructor: Dr. Ijaz Hussain")
    st.write("Domain: Technology Support")
    st.divider()
    st.header(" Try asking about:")
    st.write("- My WiFi is not working")
    st.write("- My laptop is very slow")
    st.write("- I forgot my password")
    st.write("- I think I have a virus")
    st.write("- My battery drains fast")
    st.write("- Printer is not printing")
    st.write("- My phone keeps crashing")
    st.divider()
    if st.button(" Clear Chat"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Chat cleared! How can I help you with your tech issue?"}
        ]
        st.rerun()
# 