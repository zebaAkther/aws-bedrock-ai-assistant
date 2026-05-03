import streamlit as st
import boto3
import json

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Bedrock AI",
    page_icon="🤖",
    layout="wide"
)

# =========================
# PREMIUM CSS (NEXT LEVEL)
# =========================
st.markdown("""
<style>

/* ===== Background ===== */
.stApp {
    background: linear-gradient(135deg, #020617, #0f172a);
    color: #e2e8f0;
}

/* ===== Sidebar ===== */
section[data-testid="stSidebar"] {
    background: #020617;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* ===== Title ===== */
h1 {
    text-align: center;
    color: white;
}

/* ===== Chat Container ===== */
.chat-container {
    max-width: 850px;
    margin: auto;
}

/* ===== User Bubble ===== */
.user-msg {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    padding: 14px;
    border-radius: 16px;
    margin: 10px 0;
    color: white;
    text-align: right;
}

/* ===== Bot Bubble ===== */
.bot-msg {
    background: #111827;
    padding: 14px;
    border-radius: 16px;
    margin: 10px 0;
    color: #e5e7eb;
}

/* ===== INPUT FIX (IMPORTANT PART) ===== */
.stTextInput input {
    background-color: #ffffff !important;
    color: #000000 !important;
    border-radius: 12px;
    padding: 12px;
    font-size: 16px;
    border: 2px solid #6366f1;
}

/* Placeholder */
.stTextInput input::placeholder {
    color: #6b7280 !important;
}

/* ===== BUTTON ===== */
.stButton button {
    border-radius: 12px;
    background: #22c55e;
    color: black;
    font-weight: bold;
    height: 45px;
}

/* Hover */
.stButton button:hover {
    background: #16a34a;
}

/* ===== Remove ugly white header ===== */
header {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)
# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.markdown("## ⚙️ AWS Configuration")

    aws_access_key = st.text_input("Access Key", type="password")
    aws_secret_key = st.text_input("Secret Key", type="password")

    region = st.selectbox(
        "Region",
        ["us-east-1", "us-west-2"]
    )

    connect = st.button("🚀 Connect")

    st.markdown("---")
    st.caption("✨ Powered by Amazon Bedrock")

# =========================
# TITLE
# =========================
st.markdown("# 🤖 Bedrock AI Chat")

# =========================
# SESSION STATE
# =========================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# =========================
# AWS CLIENT
# =========================
def get_client():
    return boto3.client(
        "bedrock-runtime",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=region
    )

# =========================
# MODEL CALL
# =========================
def call_model(prompt):
    client = get_client()

    body = {
        "prompt": prompt,
        "max_gen_len": 200,
        "temperature": 0.7,
        "top_p": 0.9
    }

    response = client.invoke_model(
        modelId="meta.llama3-8b-instruct-v1:0",
        body=json.dumps(body),
        contentType="application/json",
        accept="application/json"
    )

    result = json.loads(response["body"].read())
    return result["generation"]

# =========================
# INPUT AREA
# =========================
col1, col2 = st.columns([9, 1])

with col1:
    user_input = st.text_input(
        "",
        placeholder="💬 Ask anything...",
        label_visibility="collapsed"
    )

with col2:
    send = st.button("➤")

# =========================
# CHAT LOGIC
# =========================
if send and user_input:
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    try:
        reply = call_model(user_input)
    except Exception as e:
        reply = f"❌ Error: {str(e)}"

    st.session_state.chat_history.append({
        "role": "bot",
        "content": reply
    })

# =========================
# DISPLAY CHAT
# =========================
st.markdown("<div class='chat-container'>", unsafe_allow_html=True)

for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(
            f"<div class='user-msg'>💬 {msg['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div class='bot-msg'>🤖 {msg['content']}</div>",
            unsafe_allow_html=True
        )

st.markdown("</div>", unsafe_allow_html=True)