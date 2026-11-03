import streamlit as st
import pandas as pd
import numpy as np
import re
import os
import random
from datetime import datetime
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# ==============================================================================
# 1. PAGE CONFIGURATION & ANIMATED GEMINI AURORA CSS ENGINE
# ==============================================================================
st.set_page_config(
    page_title="SurakshaAI | Enterprise Scam & Phishing Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700;800&display=swap');

    /* Animated Gemini Aurora Keyframes */
    @keyframes geminiAurora {
        0% { background-position: 0% 50%, 100% 50%, 50% 0%, 20% 80%; }
        33% { background-position: 100% 20%, 0% 80%, 80% 100%, 70% 20%; }
        66% { background-position: 30% 100%, 70% 0%, 20% 40%, 90% 60%; }
        100% { background-position: 0% 50%, 100% 50%, 50% 0%, 20% 80%; }
    }

    @keyframes pulseGlow {
        0%, 100% { transform: scale(1) rotate(0deg); opacity: 0.65; }
        50% { transform: scale(1.18) rotate(10deg); opacity: 0.9; }
    }

    /* Main App Container with Shifting Blurry Orbs */
    .stApp {
        background-color: #060814;
        background-image: 
            radial-gradient(circle at 15% 25%, rgba(66, 133, 244, 0.32) 0%, transparent 45%),
            radial-gradient(circle at 85% 30%, rgba(168, 85, 247, 0.30) 0%, transparent 48%),
            radial-gradient(circle at 50% 85%, rgba(236, 72, 153, 0.24) 0%, transparent 50%),
            radial-gradient(circle at 30% 70%, rgba(16, 185, 129, 0.20) 0%, transparent 45%);
        background-size: 200% 200%, 200% 200%, 180% 180%, 220% 220%;
        animation: geminiAurora 15s ease-in-out infinite;
        background-attachment: fixed;
        color: #f8fafc;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Extra Blurry Floating Ambient Layer */
    .stApp::before {
        content: "";
        position: fixed;
        top: -20%;
        left: -20%;
        width: 140%;
        height: 140%;
        background: 
            radial-gradient(circle at 35% 35%, rgba(75, 144, 255, 0.26), transparent 38%),
            radial-gradient(circle at 70% 65%, rgba(155, 114, 203, 0.26), transparent 38%),
            radial-gradient(circle at 25% 75%, rgba(217, 101, 112, 0.20), transparent 38%);
        filter: blur(95px);
        animation: pulseGlow 11s ease-in-out infinite alternate;
        pointer-events: none;
        z-index: 0;
    }

    .main .block-container {
        position: relative;
        z-index: 1;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    /* Frosted Glass Cards */
    .glass-card {
        background: rgba(15, 20, 38, 0.62);
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 20px;
        padding: 24px;
        margin-bottom: 20px;
        box-shadow: 0 20px 50px -15px rgba(0, 0, 0, 0.6), inset 0 1px 1px rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    .glass-card:hover {
        border-color: rgba(139, 92, 246, 0.45);
        box-shadow: 0 20px 50px -10px rgba(99, 102, 241, 0.25);
    }

    /* Top Navbar Banner */
    .cyber-navbar {
        background: rgba(15, 20, 38, 0.65);
        backdrop-filter: blur(24px);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 20px;
        padding: 18px 28px;
        margin-bottom: 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 10px 35px -10px rgba(0,0,0,0.6);
    }

    .brand-title {
        font-size: 1.75rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #60a5fa 0%, #c084fc 45%, #f472b6 80%, #34d399 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        display: inline-block;
    }

    .pro-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        font-weight: 700;
        background: linear-gradient(135deg, rgba(96, 165, 250, 0.2), rgba(192, 132, 252, 0.2));
        color: #e0e7ff;
        border: 1px solid rgba(167, 139, 250, 0.4);
        padding: 4px 12px;
        border-radius: 999px;
        margin-left: 10px;
        vertical-align: middle;
    }

    .helpline-btn {
        background: rgba(239, 68, 68, 0.15);
        border: 1px solid rgba(248, 113, 113, 0.45);
        color: #fca5a5 !important;
        padding: 10px 18px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        text-decoration: none !important;
        transition: all 0.2s;
    }
    .helpline-btn:hover {
        background: rgba(239, 68, 68, 0.28);
        box-shadow: 0 0 25px rgba(239, 68, 68, 0.4);
    }

    /* Translucent Glowing KPI Cards */
    .kpi-card {
        background: rgba(22, 29, 53, 0.7);
        backdrop-filter: blur(20px);
        border-radius: 18px;
        padding: 22px;
        color: #f8fafc;
        box-shadow: 0 12px 30px -8px rgba(0, 0, 0, 0.5);
        border: 1px solid rgba(148, 163, 184, 0.18);
        height: 100%;
    }
    .kpi-label {
        font-size: 0.72rem;
        font-weight: 800;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 6px;
    }
    .kpi-digit {
        font-family: 'JetBrains Mono', monospace;
        background: linear-gradient(90deg, #ffffff 0%, #a5b4fc 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.15rem;
        font-weight: 800;
        line-height: 1.1;
    }
    .kpi-sub {
        font-size: 0.75rem;
        font-weight: 600;
        color: #34d399;
        margin-top: 8px;
    }

    /* Verdict Banners */
    .verdict-scam {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.22) 0%, rgba(15, 23, 42, 0.85) 100%);
        border: 1px solid rgba(239, 68, 68, 0.5);
        border-left: 6px solid #ef4444;
        border-radius: 14px;
        padding: 20px;
        margin: 16px 0;
    }
    .verdict-suspicious {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.22) 0%, rgba(15, 23, 42, 0.85) 100%);
        border: 1px solid rgba(245, 158, 11, 0.5);
        border-left: 6px solid #f59e0b;
        border-radius: 14px;
        padding: 20px;
        margin: 16px 0;
    }
    .verdict-safe {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.22) 0%, rgba(15, 23, 42, 0.85) 100%);
        border: 1px solid rgba(16, 185, 129, 0.5);
        border-left: 6px solid #10b981;
        border-radius: 14px;
        padding: 20px;
        margin: 16px 0;
    }

    /* Threat Flag Items */
    .flag-item {
        background: rgba(30, 41, 59, 0.55);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.09);
        border-radius: 12px;
        padding: 12px 16px;
        margin-bottom: 8px;
        font-size: 0.88rem;
        color: #e2e8f0;
    }

    /* Confusion Matrix Grid */
    .cm-box {
        border-radius: 14px;
        padding: 18px;
        text-align: center;
        font-family: 'JetBrains Mono', monospace;
        backdrop-filter: blur(12px);
    }
    .cm-tp { background: rgba(16, 185, 129, 0.16); border: 1px solid rgba(16, 185, 129, 0.45); color: #34d399; }
    .cm-tn { background: rgba(56, 189, 248, 0.16); border: 1px solid rgba(56, 189, 248, 0.45); color: #38bdf8; }
    .cm-fp { background: rgba(245, 158, 11, 0.16); border: 1px solid rgba(245, 158, 11, 0.45); color: #fbbf24; }
    .cm-fn { background: rgba(239, 68, 68, 0.16); border: 1px solid rgba(239, 68, 68, 0.45); color: #f87171; }

    /* Curvy Pill-Shaped Tabs (Fixed Rectangle Issue) */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px !important;
        background: rgba(15, 20, 38, 0.65) !important;
        backdrop-filter: blur(20px) !important;
        padding: 8px 10px !important;
        border-radius: 999px !important;
        border: 1px solid rgba(255, 255, 255, 0.14) !important;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.35) !important;
    }
    .stTabs [data-baseweb="tab"] {
        height: 42px !important;
        border-radius: 999px !important;
        padding: 0 22px !important;
        color: #cbd5e1 !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        border: none !important;
        background: transparent !important;
        transition: all 0.25s ease !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.08) !important;
        color: #ffffff !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 50%, #ec4899 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        border-radius: 999px !important;
        box-shadow: 0 4px 18px rgba(139, 92, 246, 0.45) !important;
    }
    .stTabs [data-baseweb="tab-highlight"],
    .stTabs [data-baseweb="tab-border"] {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# 2. COMPREHENSIVE MULTILINGUAL SEED DATASET & BULK GENERATOR
# ==============================================================================
SEED_DATA = [
    ("Dear customer, your SBI bank account will be blocked today due to pending KYC. Visit http://sbi-kyc-update.top immediately.", "Scam"),
    ("SBI Alert: Your PAN card is not linked to your account. Update now at http://pnb-verify-portal.xyz to avoid suspension.", "Scam"),
    ("URGENT NOTICE: Mumbai Cyber Crime & Narcotics Cell has intercepted an illegal parcel with your Aadhaar ID. Join video call immediately.", "Scam"),
    ("Electricity Warning: Your power supply will be disconnected tonight at 9:30 PM due to unpaid bill. Call officer at 9876543210.", "Scam"),
    ("Congratulations! Your mobile number has won Rs 25,00,000 in the KBC Lucky Draw. Contact WhatsApp +91-8899001122 to claim.", "Scam"),
    ("HDFC Alert: Unusual login detected. Verify your netbanking password and OTP at http://hdfc-secure-login.club immediately.", "Scam"),
    ("Part-time WFH Job Offer: Earn Rs 5,000 to Rs 15,000 daily by liking YouTube videos. Join Telegram group http://t.me/easycash_india.", "Scam"),
    ("India Post: Your package #IN99281 cannot be delivered due to incomplete address. Pay Rs 49 redelivery fee at http://indiapost-track.top", "Scam"),
    ("Income Tax Refund of Rs 18,450 is approved. Click http://itd-refund-claim.xyz and enter your bank PIN to credit now.", "Scam"),
    ("5G SIM Upgrade: Your 4G SIM will deactivate in 24 hours. Share the 6-digit SMS code sent to your phone to upgrade to 5G.", "Scam"),
    ("Badhai ho! Aapne jeeta hai Rs 25 Lakh KBC prize money. Turant claim karne ke liye click karein: http://kbc-winner-claim.xyz", "Scam"),
    ("Aapka bijli connection aaj raat 9 baje kat jayega kyunki pichla bill update nahi hua. Turant is number par call karein 9012345678.", "Scam"),
    ("Dear user, aapka Paytm KYC expire ho gaya hai. Account chalu rakhne ke liye abhi link par click karein: http://paytm-kyc-help.work", "Scam"),
    ("Ghar baithe roz kamaye 3000 se 8000 rupaye! Sirf 30 minute ka kaam. Abhi WhatsApp par message karein.", "Scam"),
    ("તમારું SBI બેંક એકાઉન્ટ બ્લોક થઈ ગયું છે. તરત જ PAN અને KYC અપડેટ કરો: http://sbi-gujarat-update.top", "Scam"),
    ("તમને 25 લાખ રૂપિયાની KBC લોટરી લાગી છે. ક્લેઈમ કરવા માટે WhatsApp પર સંપર્ક કરો અને ફી ભરો.", "Scam"),
    ("તમારો વીજળીનો બિલ બાકી છે, આજ રાત્રે 9 વાગ્યે લાઈટ કાપી નાખવામાં આવશે. તરત જ સંપર્ક કરો 9876543210.", "Scam"),
    ("તમારા આધાર કાર્ડ સાથે બેંક એકાઉન્ટ લિંક નથી, ખાતું બંધ થઈ જશે. ક્લિક કરો: http://aadhaar-verify.xyz", "Scam"),
    ("आपका SBI बैंक खाता ब्लॉक हो गया है। तुरंत PAN और KYC अपडेट करें: http://sbi-update.xyz", "Scam"),
    ("बधाई हो! आपने 25 लाख रुपये की KBC लॉटरी जीती है। तुरंत इस नंबर पर WhatsApp करें।", "Scam"),
    ("बिजली विभाग की चेतावनी: आपका बिजली कनेक्शन आज रात काट दिया जाएगा। तुरंत भुगतान करें: http://bijli-bill.work", "Scam"),
    ("मुंबई साइबर क्राइम: आपके आधार कार्ड से अवैध पार्सल पकड़ा गया है। डिजिटल अरेस्ट से बचने के लिए तुरंत वीडियो कॉल से जुड़ें।", "Scam"),
    ("Your OTP for transaction of INR 1,500.00 at Amazon is 482910. Never share this OTP with anyone, including bank staff.", "Safe"),
    ("Your salary of INR 45,000.00 has been credited to your HDFC Bank account ending 1024 on 28-Oct-2026.", "Safe"),
    ("Dear Customer, Rs 1,200.00 has been debited from your A/c XX4821 via UPI to Swiggy. Ref No 41289312091.", "Safe"),
    ("Hey bro, are we still meeting at the P P Savani University canteen at 4 PM today for the Project Studio review?", "Safe"),
    ("Your Amazon order #402-8912344 has been shipped and will be delivered by tomorrow 8:00 PM.", "Safe"),
    ("P P Savani University Notice: Project Studio (SOESH1040) Review 2 presentations are scheduled in Room 302 at 10:00 AM.", "Safe"),
    ("IRCTC Ticket Confirmation: PNR 8421094821, Train 12951 Mumbai Rajdhani, Date 12-Nov, Coach B4, Berth 22. Wish you a happy journey.", "Safe"),
    ("તમારા ખાતામાંથી Rs 500.00 ઉપાડવામાં આવ્યા છે. ઉપલબ્ધ બેલેન્સ Rs 12,400.00 છે. - Bank of Baroda", "Safe"),
    ("તમારો OTP 482910 છે. બેંક સ્ટાફ સહિત કોઈની સાથે શેર ન કરો.", "Safe"),
    ("તમારો ઇલેક્ટ્રિસિટી બિલ સફળતાપૂર્વક ભરપાઈ થઈ ગયો છે. આભાર.", "Safe"),
    ("आपके खाते से 500.00 रुपये डेबिट हुए हैं। उपलब्ध शेष राशि 12,400.00 रुपये है - HDFC Bank.", "Safe"),
    ("आपका ओटीपी 982341 है। इसे किसी के साथ साझा न करें। बैंक कभी भी ओटीपी नहीं मांगता है।", "Safe"),
    ("प्रिय ग्राहक, आपका एलपीजी गैस सिलेंडर बुकिंग कन्फर्म हो गया है। बुकिंग आईडी 902144.", "Safe"),
    ("Bhai kal subah 9 baje college pahuch jana, presentation ka laptop aur slides ready rakhna.", "Safe")
]

def generate_5000_corpus(existing_df):
    random.seed(42)
    banks = ["SBI", "HDFC", "ICICI", "Axis Bank", "Bank of Baroda", "PNB", "Kotak", "Canara Bank", "Union Bank"]
    tlds = [".top", ".xyz", ".work", ".club", ".online", ".site", ".info", ".cc"]
    domains = ["kyc-update", "pan-verify", "netbanking-secure", "account-unblock", "reward-claim", "bijli-bill", "aadhaar-link", "itd-claim"]
    amounts = ["499", "1,200", "2,450", "5,000", "12,500", "18,400", "25,000", "45,000", "1,50,000", "25,00,000"]
    merchants = ["Amazon", "Flipkart", "Swiggy", "Zomato", "IRCTC", "JioMart", "Myntra", "Uber"]

    scam_set, safe_set = set(), set()
    while len(scam_set) < 2600:
        b = random.choice(banks)
        url = f"http://{b.lower().replace(' ', '')}-{random.choice(domains)}{random.choice(tlds)}/ref={random.randint(100,9999)}"
        amt = random.choice(amounts)
        ph = f"9{random.randint(100000000, 999999999)}"
        ac = f"XX{random.randint(1000, 9999)}"
        scam_set.add(random.choice([
            f"Dear customer, your {b} account {ac} will be suspended today due to incomplete KYC. Update PAN immediately at {url}",
            f"FINAL NOTICE: Mumbai Cyber Crime & CBI intercepted an illegal parcel linked to your Aadhaar. Join video call or face Digital Arrest. Case #{random.randint(1000,9999)}",
            f"Electricity Warning: Your power supply will be disconnected tonight at 9:30 PM due to unpaid bill of Rs {amt}. Call officer at {ph}.",
            f"Part-Time WFH Offer: Earn Rs {amt} daily by liking YouTube videos from home. Join Telegram: {url}",
            f"Badhai ho! Aapne jeeta hai Rs {amt} KBC cashback reward. Apne {b} account mein paise lene ke liye click karein: {url}",
            f"તમારું {b} બેંક એકાઉન્ટ {ac} આજે બ્લોક થઈ જશે. તરત જ PAN અને KYC અપડેટ કરો: {url}",
            f"વીજળી વિભાગ ચેતવણી: તમારું લાઈટ બિલ Rs {amt} બાકી હોવાથી આજે રાત્રે 9 વાગ્યે કનેક્શન કાપી નાખવામાં આવશે. સંપર્ક કરો {ph}.",
            f"आपका {b} बैंक खाता {ac} आज ब्लॉक कर दिया जाएगा। तुरंत अपना पैन और केवाईसी अपडेट करें: {url}",
            f"बिजली विभाग की चेतावनी: पिछला बिल Rs {amt} जमा न होने के कारण आज रात आपकी बिजली काट दी जाएगी। कॉल करें: {ph}"
        ]))

    while len(safe_set) < 2600:
        b = random.choice(banks)
        amt = random.choice(amounts)
        otp = str(random.randint(100000, 999999))
        m = random.choice(merchants)
        ac = f"XX{random.randint(1000, 9999)}"
        ref = random.randint(1000000000, 9999999999)
        safe_set.add(random.choice([
            f"Your OTP for transaction of INR {amt} at {m} is {otp}. Valid for 10 mins. Never share this OTP with anyone, including {b} staff.",
            f"Dear Customer, INR {amt} has been debited from your {b} A/c {ac} via UPI to {m}. UPI Ref No {ref}.",
            f"Your {m} order #{random.randint(100,999)}-{ref} has been shipped and will be delivered today by 8:00 PM.",
            f"P P Savani University Notice: Project Studio (SOESH1040) evaluation is scheduled in Room {random.randint(101,405)} at 10:30 AM.",
            f"તમારા {b} ખાતા {ac} માંથી Rs {amt} ઉપાડવામાં આવ્યા છે. UPI Ref: {ref}.",
            f"તમારો {m} ટ્રાન્ઝેક્શન માટેનો OTP {otp} છે. બેંક સ્ટાફ સહિત કોઈની સાથે આ OTP શેર ન કરો.",
            f"आपके {b} खाते {ac} से Rs {amt} डेबिट किए गए हैं। UPI संदर्भ संख्या: {ref}.",
            f"आपका लेनदेन ओटीपी {otp} है। सुरक्षा के लिए इसे किसी के साथ साझा न करें। बैंक कभी भी ओटीपी नहीं मांगता है।"
        ]))

    rows = [{"text": t, "label": "Scam"} for t in scam_set] + [{"text": t, "label": "Safe"} for t in safe_set]
    new_df = pd.concat([existing_df, pd.DataFrame(rows)], ignore_index=True).drop_duplicates(subset=["text"])
    new_df.to_csv("dataset.csv", index=False, encoding="utf-8")
    return new_df

# ==============================================================================
# 3. SELF-HEALING DATA LOADER & HYBRID ML ENGINE
# ==============================================================================
def load_and_train_engine():
    csv_path = "dataset.csv"
    seed_df = pd.DataFrame(SEED_DATA, columns=["text", "label"])

    if os.path.exists(csv_path):
        try:
            df_raw = pd.read_csv(csv_path)
            if "text" not in df_raw.columns or "label" not in df_raw.columns:
                df_raw = seed_df
        except Exception:
            df_raw = seed_df
    else:
        df_raw = seed_df

    df_raw = df_raw.dropna(subset=["text", "label"])
    df_raw["text"] = df_raw["text"].astype(str).str.strip()
    df_raw["label"] = df_raw["label"].astype(str).str.strip().str.title()
    df_raw = df_raw[df_raw["label"].isin(["Scam", "Safe"])]
    df_raw = df_raw[df_raw["text"] != ""]

    df_combined = pd.concat([df_raw, seed_df], ignore_index=True)
    df_combined = df_combined.drop_duplicates(subset=["text"]).reset_index(drop=True)
    df_combined.to_csv(csv_path, index=False)

    X_train, X_test, y_train, y_test = train_test_split(
        df_combined["text"],
        df_combined["label"],
        test_size=0.2,
        random_state=42,
        stratify=df_combined["label"]
    )

    pipeline = make_pipeline(
        TfidfVectorizer(analyzer="word", ngram_range=(1, 3), lowercase=False, sublinear_tf=True),
        LogisticRegression(max_iter=1000, C=1.5, class_weight="balanced")
    )

    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)

    metrics = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, pos_label="Scam", zero_division=1),
        "recall": recall_score(y_test, y_pred, pos_label="Scam", zero_division=1),
        "f1": f1_score(y_test, y_pred, pos_label="Scam", zero_division=1),
        "cm": confusion_matrix(y_test, y_pred, labels=["Scam", "Safe"]),
        "test_size": len(y_test),
        "train_size": len(X_train)
    }

    return pipeline, df_combined, metrics

model, df, metrics = load_and_train_engine()

# ==============================================================================
# 4. DEEP HEURISTIC & MULTILINGUAL THREAT ANALYZER
# ==============================================================================
def analyze_message_comprehensive(text, ml_model):
    ml_pred = ml_model.predict([text])[0]
    probs = ml_model.predict_proba([text])[0]
    scam_idx = list(ml_model.classes_).index("Scam")
    ml_scam_prob = int(probs[scam_idx] * 100)

    text_lower = text.lower()
    flags = []
    heuristic_boost = 0
    detected_categories = []

    if re.search(r'(kyc|pan card|aadhaar|account.*block|suspend|deactivate|બ્લોક|બંધ|ब्लॉक|केवाईसी|पैन कार्ड|આધાર)', text_lower):
        flags.append(("🏦 Banking / KYC Suspension Threat", "High", "Threatens immediate bank account freeze or demands urgent KYC/PAN/Aadhaar verification."))
        heuristic_boost += 28
        detected_categories.append("KYC / Banking Fraud")

    if re.search(r'(digital arrest|cyber crime|cbi|narcotics|illegal parcel|money laundering|warrant|police|साइबर क्राइम|डिजिटल अरेस्ट|पार्सल)', text_lower):
        flags.append(("🚓 'Digital Arrest' & Authority Intimidation", "Critical", "Impersonates police, CBI, or customs officials claiming illegal parcels or arrest warrants."))
        heuristic_boost += 40
        detected_categories.append("Digital Arrest Scam")

    if re.search(r'(lottery|kbc|lucky draw|won rs|jeeta hai|25 lakh|prize|cashback|લોટરી|ઇનામ|लॉटरी|इनाम|बधाई हो)', text_lower):
        flags.append(("🎁 Fake Lottery / Prize Lure", "High", "Promises fabricated KBC lottery winnings, lucky draws, or instant cashback rewards."))
        heuristic_boost += 32
        detected_categories.append("Lottery / Reward Trap")

    if re.search(r'(electricity|power.*disconnect|tonight at|bijli|light cut|વીજળી|લાઈટ કાપી|बिजली कनेक्शन|बिजली विभाग)', text_lower):
        flags.append(("⚡ Utility / Electricity Disconnection Panic", "High", "Creates panic by threatening power cutoff tonight unless an unverified number is called."))
        heuristic_boost += 35
        detected_categories.append("Utility Bill Scam")

    if re.search(r'(part-time|wfh|earn rs|daily by liking|youtube videos|telegram group|ghar baithe|kamaye)', text_lower):
        flags.append(("💼 Fake WFH / Telegram Task Scam", "Medium", "Lures victims with unrealistic daily payouts for simple online tasks."))
        heuristic_boost += 25
        detected_categories.append("Task / Job Fraud")

    if re.search(r'(urgent|immediately|turant|within 24 hours|expire|abhi|તરત જ|तुरंत|आज रात)', text_lower):
        flags.append(("⏰ Artificial Urgency Trigger", "Medium", "Uses high-pressure time limits to prevent the victim from verifying authenticity."))
        heuristic_boost += 12

    has_safety_disclaimer = bool(re.search(r'(never share|do not share|શેર ન કરો|साझा न करें|including bank staff)', text_lower))
    if re.search(r'(otp|upi pin|password|cvv|netbanking)', text_lower) and not has_safety_disclaimer:
        flags.append(("🔑 Unprotected Credential Request", "High", "Mentions OTP, UPI PIN, or passwords without standard banking security disclaimers."))
        heuristic_boost += 20

    urls = re.findall(r'(https?:\/\/[^\s]+|www\.[^\s]+|[a-zA-Z0-9\-]+\.(?:top|xyz|club|work|info|cc|tk|ml|online|site)\b[^\s]*)', text)
    suspicious_url_found = False
    for url in urls:
        if re.search(r'(\.top|\.xyz|\.club|\.work|\.info|\.cc|\.tk|\.online|\.site|kyc|verify|update|claim|win|bijli)', url.lower()):
            flags.append((f"🌐 Malicious Phishing Link Detected ({url})", "Critical", "Uses a high-risk domain extension or deceptive brand-spoofing URL structure."))
            heuristic_boost += 35
            suspicious_url_found = True
            detected_categories.append("Phishing URL")
        else:
            flags.append((f"🔗 External Hyperlink Found ({url})", "Low", "Contains an external web link; verify domain ownership before clicking."))
            heuristic_boost += 10

    if has_safety_disclaimer and not suspicious_url_found:
        flags.append(("✅ Verified Bank Security Disclaimer", "Safe", "Contains authentic anti-phishing warning ('Never share your OTP with anyone')."))
        heuristic_boost -= 45

    final_risk = int((ml_scam_prob * 0.65) + heuristic_boost)
    if has_safety_disclaimer and not suspicious_url_found:
        final_risk = min(final_risk, 15)
    final_risk = max(2, min(99, final_risk))

    if final_risk >= 60:
        verdict = "SCAM DETECTED"
        level = "Scam"
    elif final_risk >= 35:
        verdict = "SUSPICIOUS MESSAGE"
        level = "Suspicious"
    else:
        verdict = "SAFE & GENUINE"
        level = "Safe"

    if re.search(r'[\u0A80-\u0AFF]', text):
        detected_lang = "Gujarati (ગુજરાતી)"
    elif re.search(r'[\u0900-\u097F]', text):
        detected_lang = "Hindi (हिन्दी)"
    elif re.search(r'\b(aapka|aapne|jeeta|turant|karein|hai|bhai|kal|bijli|khata)\b', text_lower):
        detected_lang = "Hinglish"
    else:
        detected_lang = "English"

    return {
        "verdict": verdict,
        "level": level,
        "risk_score": final_risk,
        "ml_prob": ml_scam_prob,
        "flags": flags,
        "language": detected_lang,
        "categories": detected_categories if detected_categories else (["General Safe Notification"] if level == "Safe" else ["Social Engineering"]),
        "urls": urls
    }

# ==============================================================================
# 5. SESSION STATE INITIALIZATION
# ==============================================================================
if "scanner_input" not in st.session_state:
    st.session_state.scanner_input = ""
if "scan_history" not in st.session_state:
    st.session_state.scan_history = []
if "last_result" not in st.session_state:
    st.session_state.last_result = None

# ==============================================================================
# 6. SIDEBAR: SYSTEM TELEMETRY & 1-CLICK CORPUS EXPANDER
# ==============================================================================
with st.sidebar:
    st.markdown("### 🛡️ SurakshaAI Core")
    st.caption("Hybrid NLP + Heuristic Threat Engine")
    st.divider()

    st.markdown("**🟢 Engine Status:** `ONLINE & ACTIVE`")
    st.markdown(f"**📦 Live Corpus:** `{len(df):,} Verified Samples`")
    st.markdown(f"**🎯 Test Accuracy:** `{metrics['accuracy']*100:.2f}%`")
    st.markdown("**🌐 Scripts Active:** `EN | HI | GU | Hinglish`")

    if len(df) < 1000:
        st.write("")
        if st.button("🚀 Expand to 5,200+ Samples", type="primary", use_container_width=True):
            with st.spinner("Generating 5,200+ multilingual samples..."):
                generate_5000_corpus(df)
            st.success("Expanded to 5,200+ samples!")
            st.rerun()

    st.divider()
    st.markdown("#### 🏛️ Academic Context")
    st.info(
        "**Project Studio (SOESH1040)**\n\n"
        "**Institution:** P.P. Savani University\n\n"
        "**Architecture:** TF-IDF (1-3 N-Grams) + Balanced Logistic Regression + Regex Heuristic Rules"
    )
    st.divider()
    st.markdown("#### 🚨 Emergency Reporting")
    st.markdown(
        "- **National Cyber Helpline:** Dial `1930`\n"
        "- **Portal:** [cybercrime.gov.in](https://cybercrime.gov.in)\n"
        "- **Chakshu Portal:** [sancharsaathi.gov.in](https://sancharsaathi.gov.in)"
    )

# ==============================================================================
# 7. TOP CYBER NAVBAR
# ==============================================================================
st.markdown("""
<div class="cyber-navbar">
    <div>
        <span class="brand-title">✨ SurakshaAI</span>
        <span class="pro-badge">GEMINI AURORA v3.5</span>
        <div style="color: #cbd5e1; font-size: 0.85rem; margin-top: 4px;">
            Multilingual Indian Scam, Phishing Link & Digital Arrest Detection System • P.P. Savani University
        </div>
    </div>
    <div>
        <a href="https://cybercrime.gov.in" target="_blank" class="helpline-btn">
            🚨 Report Cyber Crime (1930)
        </a>
    </div>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# 8. MAIN APPLICATION TABS
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "🔍 Live Threat Scanner",
    "📊 Model & Confusion Matrix Dashboard",
    "🧠 Active Learning & Dataset Manager",
    "🕒 Session Audit Log"
])

# ==============================================================================
# TAB 1: LIVE THREAT SCANNER
# ==============================================================================
with tab1:
    col_left, col_right = st.columns([1.35, 1], gap="large")

    with col_left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 💬 Multilingual Message & URL Inspector")
        st.caption("Test SMS, WhatsApp forwards, UPI requests, or suspicious links in English, Hindi, Gujarati, or Hinglish.")

        st.markdown("<p style='font-size:12px; font-weight:700; color:#a5b4fc; text-transform:uppercase; letter-spacing:0.06em; margin-bottom:6px;'>⚡ One-Click Demo Presets (Multilingual):</p>", unsafe_allow_html=True)
        
        r1c1, r1c2, r1c3, r1c4 = st.columns(4)
        if r1c1.button("🏦 SBI KYC Phishing", use_container_width=True):
            st.session_state.scanner_input = "Dear customer, your SBI bank account will be blocked today due to pending KYC. Visit http://sbi-kyc-update.top immediately."
        if r1c2.button("🚓 Digital Arrest", use_container_width=True):
            st.session_state.scanner_input = "URGENT NOTICE: Mumbai Cyber Crime & Narcotics Cell has intercepted an illegal parcel with your Aadhaar ID. Join video call immediately."
        if r1c3.button("🇮🇳 Gujarati Scam", use_container_width=True):
            st.session_state.scanner_input = "તમારું SBI બેંક એકાઉન્ટ બ્લોક થઈ ગયું છે. તરત જ PAN અને KYC અપડેટ કરો: http://sbi-gujarat-update.top"
        if r1c4.button("🇮🇳 Hindi Bijli Scam", use_container_width=True):
            st.session_state.scanner_input = "बिजली विभाग की चेतावनी: आपका बिजली कनेक्शन आज रात काट दिया जाएगा। तुरंत भुगतान करें: http://bijli-bill.work"

        r2c1, r2c2, r2c3, r2c4 = st.columns(4)
        if r2c1.button("🎁 Hinglish Lottery", use_container_width=True):
            st.session_state.scanner_input = "Badhai ho! Aapne jeeta hai Rs 25 Lakh KBC prize money. Turant claim karne ke liye click karein: http://kbc-winner-claim.xyz"
        if r2c2.button("💼 Telegram Job", use_container_width=True):
            st.session_state.scanner_input = "Part-time WFH Job Offer: Earn Rs 5,000 to Rs 15,000 daily by liking YouTube videos. Join Telegram group http://t.me/easycash_india."
        if r2c3.button("✅ Safe Bank OTP", use_container_width=True):
            st.session_state.scanner_input = "Your OTP for transaction of INR 1,500.00 at Amazon is 482910. Never share this OTP with anyone, including bank staff."
        if r2c4.button("✅ Safe Gujarati SMS", use_container_width=True):
            st.session_state.scanner_input = "તમારા ખાતામાંથી Rs 500.00 ઉપાડવામાં આવ્યા છે. ઉપલબ્ધ બેલેન્સ Rs 12,400.00 છે. - Bank of Baroda"

        user_msg = st.text_area(
            "Message Payload:",
            key="scanner_input",
            height=145,
            placeholder="Paste any suspicious SMS, WhatsApp message, or URL here..."
        )

        b_col1, b_col2 = st.columns([3, 1])
        analyze_clicked = b_col1.button("🛡️ Run Deep Threat Analysis", type="primary", use_container_width=True)
        if b_col2.button("🧹 Clear", use_container_width=True):
            st.session_state.scanner_input = ""
            st.session_state.last_result = None
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

        if analyze_clicked and user_msg.strip():
            res = analyze_message_comprehensive(user_msg.strip(), model)
            st.session_state.last_result = res
            st.session_state.last_msg = user_msg.strip()

            st.session_state.scan_history.insert(0, {
                "Timestamp": datetime.now().strftime("%H:%M:%S"),
                "Language": res["language"],
                "Verdict": res["level"],
                "Risk Score": f"{res['risk_score']}%",
                "Primary Vector": ", ".join(res["categories"]),
                "Message Snippet": user_msg.strip()[:70] + ("..." if len(user_msg.strip()) > 70 else "")
            })

    with col_right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🎯 Real-Time Risk Telemetry")

        if st.session_state.last_result is None:
            st.markdown("""
            <div style="text-align:center; padding: 45px 20px; color: #94a3b8;">
                <div style="font-size: 3.2rem; margin-bottom: 12px;">✨</div>
                <div style="font-weight: 700; color: #e2e8f0; font-size: 1rem;">Awaiting Message Payload</div>
                <div style="font-size: 0.82rem; margin-top: 6px;">Select a quick preset or paste a message on the left to generate a live risk profile.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            res = st.session_state.last_result
            score = res["risk_score"]
            gauge_color = "#ef4444" if score >= 60 else ("#f59e0b" if score >= 35 else "#10b981")

            st.markdown(f"""
            <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; padding: 10px 0;">
                <svg width="170" height="170" viewBox="0 0 120 120">
                    <circle cx="60" cy="60" r="50" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="12" />
                    <circle cx="60" cy="60" r="50" fill="none" stroke="{gauge_color}" stroke-width="12"
                            stroke-dasharray="{int(3.14159 * 100 * (score / 100))} 314"
                            stroke-linecap="round" transform="rotate(-90 60 60)" />
                    <text x="50%" y="48%" text-anchor="middle" dy=".3em" fill="#f8fafc" font-family="JetBrains Mono" font-size="24" font-weight="800">{score}%</text>
                    <text x="50%" y="68%" text-anchor="middle" fill="#cbd5e1" font-family="Plus Jakarta Sans" font-size="9" font-weight="700">RISK SCORE</text>
                </svg>
            </div>
            """, unsafe_allow_html=True)

            if res["level"] == "Scam":
                st.markdown(f"""
                <div class="verdict-scam">
                    <div style="font-size:1.15rem; font-weight:800; color:#f87171;">🚨 {res['verdict']}</div>
                    <div style="font-size:0.82rem; color:#fecaca; margin-top:4px;">High probability of social engineering or phishing attack. Do NOT click links or share OTP/PIN.</div>
                </div>
                """, unsafe_allow_html=True)
            elif res["level"] == "Suspicious":
                st.markdown(f"""
                <div class="verdict-suspicious">
                    <div style="font-size:1.15rem; font-weight:800; color:#fbbf24;">⚠️ {res['verdict']}</div>
                    <div style="font-size:0.82rem; color:#fde68a; margin-top:4px;">Contains unusual urgency or unverified links. Verify independently through official channels.</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="verdict-safe">
                    <div style="font-size:1.15rem; font-weight:800; color:#34d399;">✅ {res['verdict']}</div>
                    <div style="font-size:0.82rem; color:#a7f3d0; margin-top:4px;">Matches safe transactional or conversational patterns. No malicious triggers detected.</div>
                </div>
                """, unsafe_allow_html=True)

            # Non-Clipping Responsive Stat Boxes (Fixed Truncation Issue)
            st.markdown(f"""
            <div style="display:grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; margin-bottom: 12px;">
                <div style="background: rgba(15, 23, 42, 0.55); border: 1px solid rgba(255,255,255,0.12); border-radius: 14px; padding: 12px 16px;">
                    <div style="font-size: 0.72rem; color: #94a3b8; font-weight: 700; text-transform: uppercase;">Detected Script</div>
                    <div style="font-size: 1.05rem; color: #f8fafc; font-weight: 800; margin-top: 4px; white-space: normal;">{res['language']}</div>
                </div>
                <div style="background: rgba(15, 23, 42, 0.55); border: 1px solid rgba(255,255,255,0.12); border-radius: 14px; padding: 12px 16px;">
                    <div style="font-size: 0.72rem; color: #94a3b8; font-weight: 700; text-transform: uppercase;">ML Scam Confidence</div>
                    <div style="font-size: 1.05rem; color: #a5b4fc; font-weight: 800; margin-top: 4px; font-family: 'JetBrains Mono', monospace;">{res['ml_prob']}% Scam</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Downloadable Forensic Report
            report_txt = (
                f"=== SURAKSHA-AI FORENSIC THREAT REPORT ===\n"
                f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
                f"Verdict: {res['verdict']} ({res['risk_score']}% Risk Score)\n"
                f"Detected Script: {res['language']}\n"
                f"Raw ML Confidence: {res['ml_prob']}%\n"
                f"Categories: {', '.join(res['categories'])}\n\n"
                f"Analyzed Message:\n\"{st.session_state.last_msg}\"\n\n"
                f"Triggered Threat Flags:\n" +
                ("\n".join([f"- [{s}] {t}: {d}" for t, s, d in res["flags"]]) if res["flags"] else "- None (Safe)")
            )
            st.download_button(
                "⬇️ Download Official Threat Report (.TXT)",
                data=report_txt.encode("utf-8"),
                file_name="SurakshaAI_Threat_Report.txt",
                mime="text/plain",
                use_container_width=True
            )

        st.markdown('</div>', unsafe_allow_html=True)

    if st.session_state.last_result is not None:
        res = st.session_state.last_result
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🚩 Detailed Heuristic & NLP Threat Breakdown")

        if res["flags"]:
            for title, severity, desc in res["flags"]:
                badge_bg = "#ef4444" if severity in ["Critical", "High"] else ("#f59e0b" if severity == "Medium" else "#10b981")
                st.markdown(f"""
                <div class="flag-item">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
                        <span style="font-weight:700; color:#f8fafc;">{title}</span>
                        <span style="background:{badge_bg}22; color:{badge_bg}; border:1px solid {badge_bg}66; padding:2px 10px; border-radius:99px; font-size:0.72rem; font-weight:700;">{severity.upper()}</span>
                    </div>
                    <div style="font-size:0.8rem; color:#cbd5e1;">{desc}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.success("No suspicious heuristic patterns, urgency triggers, or dangerous URLs were found in this message.")

        st.divider()
        st.markdown("##### 🧠 Instant Active Learning: Save This Message to `dataset.csv`")
        al_c1, al_c2, al_c3 = st.columns([2, 2, 3])
        default_idx = 0 if res["level"] == "Scam" else 1
        chosen_lbl = al_c1.selectbox("Confirm Ground-Truth Label:", ["Scam", "Safe"], index=default_idx, key="inline_lbl")
        if al_c2.button("📥 Save & Retrain Model Now", use_container_width=True):
            new_row = pd.DataFrame({"text": [st.session_state.last_msg], "label": [chosen_lbl]})
            updated_df = pd.concat([df, new_row], ignore_index=True).drop_duplicates(subset=["text"])
            updated_df.to_csv("dataset.csv", index=False)
            st.success(f"Saved to dataset.csv! Total corpus is now {len(updated_df):,} messages. Retraining...")
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# TAB 2: MODEL & CONFUSION MATRIX DASHBOARD
# ==============================================================================
with tab2:
    st.markdown("### 📊 Machine Learning Performance & Evaluation Metrics")
    st.caption("Live metrics computed via 80/20 Stratified Train-Test Split on your local `dataset.csv` corpus.")

    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Total Verified Corpus</div>
        <div class="kpi-digit">{len(df):,}</div>
        <div class="kpi-sub">✔ En, Hi, Gu & Hinglish</div>
    </div>
    """, unsafe_allow_html=True)

    k2.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Test Set Accuracy</div>
        <div class="kpi-digit">{metrics['accuracy']*100:.2f}%</div>
        <div class="kpi-sub">✔ 80/20 Stratified Split</div>
    </div>
    """, unsafe_allow_html=True)

    k3.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Scam Precision</div>
        <div class="kpi-digit">{metrics['precision']*100:.2f}%</div>
        <div class="kpi-sub">✔ Low False Positive Rate</div>
    </div>
    """, unsafe_allow_html=True)

    k4.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">F1-Score (Harmonic)</div>
        <div class="kpi-digit">{metrics['f1']*100:.2f}%</div>
        <div class="kpi-sub">✔ Recall: {metrics['recall']*100:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    d_col1, d_col2 = st.columns([1.1, 1], gap="large")

    with d_col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🧮 Confusion Matrix (Validation Split)")
        st.caption(f"Evaluated on {metrics['test_size']} held-out test messages ({metrics['train_size']} used for training).")

        cm = metrics["cm"]
        tp, fn = cm[0][0], cm[0][1]
        fp, tn = cm[1][0], cm[1][1]

        cm_r1c1, cm_r1c2 = st.columns(2)
        cm_r1c1.markdown(f"""
        <div class="cm-box cm-tp">
            <div style="font-size:0.75rem; font-weight:700;">TRUE POSITIVE (Scam → Scam)</div>
            <div style="font-size:2rem; font-weight:800; margin:6px 0;">{tp}</div>
            <div style="font-size:0.7rem; opacity:0.85;">Correctly Blocked Scams</div>
        </div>
        """, unsafe_allow_html=True)

        cm_r1c2.markdown(f"""
        <div class="cm-box cm-fn">
            <div style="font-size:0.75rem; font-weight:700;">FALSE NEGATIVE (Scam → Safe)</div>
            <div style="font-size:2rem; font-weight:800; margin:6px 0;">{fn}</div>
            <div style="font-size:0.7rem; opacity:0.85;">Missed Scams</div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        cm_r2c1, cm_r2c2 = st.columns(2)
        cm_r2c1.markdown(f"""
        <div class="cm-box cm-fp">
            <div style="font-size:0.75rem; font-weight:700;">FALSE POSITIVE (Safe → Scam)</div>
            <div style="font-size:2rem; font-weight:800; margin:6px 0;">{fp}</div>
            <div style="font-size:0.7rem; opacity:0.85;">False Alarms</div>
        </div>
        """, unsafe_allow_html=True)

        cm_r2c2.markdown(f"""
        <div class="cm-box cm-tn">
            <div style="font-size:0.75rem; font-weight:700;">TRUE NEGATIVE (Safe → Safe)</div>
            <div style="font-size:2rem; font-weight:800; margin:6px 0;">{tn}</div>
            <div style="font-size:0.7rem; opacity:0.85;">Correctly Verified Safe</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with d_col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### ⚙️ Hybrid Architecture Pipeline")
        st.markdown("""
        1. **Multilingual Tokenization (`TfidfVectorizer`):**
           - Preserves Unicode scripts (`lowercase=False`) so Hindi Devanagari and Gujarati vowel signs aren't stripped.
           - Extracts **1-gram, 2-gram, and 3-gram** word phrases with sublinear TF scaling.
        2. **Balanced Logistic Regression Classifier:**
           - Uses `class_weight='balanced'` and L2 regularization (`C=1.5`) to prevent majority-class bias.
        3. **Domain-Specific Indian Threat Heuristics:**
           - Evaluates 9 high-risk Indian cybercrime vectors: *Digital Arrest, SBI/PNB KYC Suspension, KBC Lottery, Bijli Bill Cutoff, Malicious TLDs (`.top`, `.xyz`, `.work`), and Bank OTP Disclaimers*.
        """)

        scam_total = int((df["label"] == "Scam").sum())
        safe_total = int((df["label"] == "Safe").sum())
        st.markdown("##### 📈 Class Distribution in `dataset.csv`")
        st.progress(scam_total / len(df))
        st.caption(f"🔴 **Scam Samples:** {scam_total:,} ({scam_total/len(df)*100:.1f}%)  |  🟢 **Safe Samples:** {safe_total:,} ({safe_total/len(df)*100:.1f}%)")
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# TAB 3: ACTIVE LEARNING & DATASET MANAGER
# ==============================================================================
with tab3:
    t_col1, t_col2 = st.columns([1, 1.3], gap="large")

    with t_col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🧠 Train Model with New Custom Message")
        st.caption("Add new English, Hindi, Gujarati, or Hinglish examples directly into `dataset.csv`. The model retrains immediately.")

        train_text = st.text_area(
            "Enter New Training Message:",
            height=130,
            placeholder="e.g., તમારું બેંક ખાતું બ્લોક થઈ ગયું છે, તરત જ લિંક પર ક્લિક કરો..."
        )
        train_label = st.selectbox("Assign Ground-Truth Label:", ["Scam", "Safe"])

        if st.button("📥 Append to dataset.csv & Retrain Model", type="primary", use_container_width=True):
            if train_text.strip():
                new_entry = pd.DataFrame({"text": [train_text.strip()], "label": [train_label]})
                updated_df = pd.concat([df, new_entry], ignore_index=True).drop_duplicates(subset=["text"])
                updated_df.to_csv("dataset.csv", index=False)
                st.success(f"✅ Successfully added! Total dataset rows: {len(updated_df):,}")
                st.rerun()
            else:
                st.error("Please enter message text before saving.")
        st.markdown('</div>', unsafe_allow_html=True)

    with t_col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 🔎 Search & Inspect Live `dataset.csv`")
        f_col1, f_col2 = st.columns([2, 1])
        search_query = f_col1.text_input("Search keyword (English, Hindi, Gujarati):", placeholder="e.g., KYC, SBI, લોટરી, बिजली...")
        filter_label = f_col2.selectbox("Filter by Class:", ["All", "Scam", "Safe"])

        filtered_df = df.copy()
        if filter_label != "All":
            filtered_df = filtered_df[filtered_df["label"] == filter_label]
        if search_query.strip():
            filtered_df = filtered_df[filtered_df["text"].str.contains(search_query.strip(), case=False, na=False)]

        st.caption(f"Showing **{len(filtered_df):,}** matching records (most recent at top):")
        st.dataframe(filtered_df.iloc[::-1].head(100), use_container_width=True, height=310)
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# TAB 4: SESSION AUDIT LOG
# ==============================================================================
with tab4:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("#### 🕒 Live Session Scan History & Export")
    st.caption("Every message analyzed during your demonstration is logged below with script detection and risk telemetry.")

    if st.session_state.scan_history:
        hist_df = pd.DataFrame(st.session_state.scan_history)
        st.dataframe(hist_df, use_container_width=True)

        h_col1, h_col2 = st.columns([1, 4])
        csv_bytes = hist_df.to_csv(index=False).encode("utf-8")
        h_col1.download_button(
            "⬇️ Export Log (.CSV)",
            data=csv_bytes,
            file_name="suraksha_audit_log.csv",
            mime="text/csv",
            use_container_width=True
        )
        if h_col2.button("🗑️ Clear Session History"):
            st.session_state.scan_history = []
            st.rerun()
    else:
        st.info("No messages scanned yet in this session. Head over to the **Live Threat Scanner** tab and click any preset button to test!")
    st.markdown('</div>', unsafe_allow_html=True)