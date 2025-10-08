# libraries
import streamlit as st
import datetime
import requests
import uuid
import pandas as pd

WEBHOOK_URL = "https://fintech.app.n8n.cloud/webhook/user_query"

st.set_page_config(page_title="🎓 Student Data Insights Assistant", page_icon="📊", layout="wide")

# one stable id per tab/session
if "session_id" not in st.session_state:
    st.session_state["session_id"] = str(uuid.uuid4())     #if multiple users use the app at the same time, each will have a different session_id

# init history
if "history" not in st.session_state:
    st.session_state.history = [
        {
            "sender": "assistant",
            "message": "Hello! I'm your Student Data Insights Assistant. "
                       "I can help you analyze student financial data insights and trends. What would you like to know?",
            "time": datetime.datetime.now().strftime("%b %d, %I:%M %p")
        }
    ]

# --- Header Section (logo inline with title) ---
import streamlit as st
from pathlib import Path

logo_path = Path(__file__).parent / "images" / "logo.png"
col_logo, col_title = st.columns([0.1, 0.8], gap="medium")
with col_logo:
    st.image(str(logo_path), width=170)
with col_title:
    st.markdown(
        """
        <div style='display: flex; align-items: center; height: 160px;'>
            <h1 style='margin:0; font-size:2rem; display: flex; align-items: center; height: 100%;'>Student Data Insights Assistant</h1>
        </div>
        """, unsafe_allow_html=True
    )
st.caption("Ask me anything about student financial data and trends")


# --- Chat rendering ---
chat_container = st.container()

with chat_container:
    for msg in st.session_state.history:
        if msg["sender"] == "assistant":
            st.markdown(
                f"""
                <div style="display:flex;align-items:center;margin:8px 0;">
                  <div style="background:#e6f2ff;padding:10px 15px;border-radius:12px;max-width:75%;">
                    {msg["message"]}
                    <div style="font-size:10px;color:gray;text-align:right;">{msg["time"]}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True
            )
            # show rows from assistant messages
            if msg.get("rows"):
                df = pd.DataFrame(msg["rows"])
                st.dataframe(df, use_container_width=True)

        else:  # user message
            st.markdown(
                f"""
                <div style="display:flex;justify-content:flex-end;margin:8px 0;">
                  <div style="background:#d1e7dd;padding:10px 15px;border-radius:12px;max-width:75%;">
                    {msg["message"]}
                    <div style="font-size:10px;color:gray;text-align:right;">{msg["time"]}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True
            )
            
            

st.markdown("""
<style>
/* ---------- Layout for quick actions ---------- */
.quick-actions, .stHorizontalBlock {
    display: flex;
    justify-content: flex-start;
    gap: 15px;
    margin-bottom: 10px;
}

/* ---------- Universal button base ---------- */
div[data-testid="stButton"] > button {
    background-color: #ffffff;        /* white background */
    color: #000000;                   /* black text */
    border: 2px solid #000000;        /* black border */
    border-radius: 8px;
    transition: all 0.3s ease;
    font-weight: 500;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

/* ---------- Hover state (blue highlight) ---------- */
div[data-testid="stButton"] > button:hover {
    background-color: #ffffff;
    color: #0b2f8a !important;        /* Beaconhouse blue text */
    border-color: #0b2f8a;            /* blue border */
    transform: translateY(-1px);
}

/* ---------- Active (clicked) state ---------- */
div[data-testid="stButton"] > button:active {
    background-color: #ffffff;
    color: #09256d !important;        /* darker blue */
    border-color: #09256d;
    transform: scale(0.98);
}

/* ---------- Quick action alignment ---------- */
.quick-actions button {
    flex: 0 0 auto;
}
.stHorizontalBlock button {
    width: 100% !important;
}
</style>
""", unsafe_allow_html=True)


st.markdown('<div class="quick-actions">', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 1, 1])
with col1:
    if st.button("📈 Show total revenue of 2024"):
        st.session_state.query = "Show total revenue of 2024"
with col2:
    if st.button("🔢 Count number of unpaid invoices "):
        st.session_state.query = "Count number of unpaid invoices "
with col3:
    if st.button("📝 Show Details of student with late paid invoices"):
        st.session_state.query = "Show Details of student with late paid invoices"

st.markdown('</div>', unsafe_allow_html=True)


# --- Input box ---
user_query = st.text_input("Type your question...", key="query", placeholder="e.g., Show me total fees collected in 2024")

if st.button("Send"):
    if not user_query.strip():
        st.warning("Please enter a question!")
    else:
        # Save user message
        st.session_state.history.append({
            "sender": "user",
            "message": user_query,
            "time": datetime.datetime.now().strftime("%b %d, %I:%M %p")
        })


        try:
            payload = {
                "query": user_query,
                "return_mode": "table",
                "limits": {"max_rows": 200},
                "hints": {
                    "default_project": "credible-market-470406-u2",
                    "dataset": "school_data",
                    "tables": [
                        {"name": "finances", "description": "Full dataset, all years"},
                        {"name": "finances_mv1", "description": "Optimized for 2023–2024 fiscal year"},
                        {"name": "finances_mv2", "description": "Optimized for 2024–2025 fiscal year"},
                        {"name": "finances_view", "description": "View for cross-year reporting"}
                    ]
                },
                "schema_text": "finances: INVOICE_NUM INT64, SYSTEM_ID INT64, STD_NAME STRING, BRANCH_ID INT64, CLASS_ID INT64, SECTION_ID INT64, GENDER STRING, ISSUE_DATE DATE, DUE_DATE DATE, PAID_DATE DATE, INVOICE_TOTAL INT64, DISCOUNTED_AMOUNT INT64, NET_PAYABLE INT64, ARREARS INT64",
                "session_id": st.session_state["session_id"],
            }

            resp = requests.post(WEBHOOK_URL, json=payload, timeout=90)

            if resp.status_code == 200:
                data = resp.json()
                answer = data.get("answer", "No answer returned from backend.")
                rows = data.get("rows", [])

                # Save both text + rows in history
                st.session_state.history.append({
                    "sender": "assistant",
                    "message": f"AI Answer: {answer}",
                    "time": datetime.datetime.now().strftime("%b %d, %I:%M %p"),
                    "rows": rows if rows else None
                })

                # If rows are returned, display as a nice Streamlit dataframe
                if rows:
                    df = pd.DataFrame(rows)
                    st.markdown("### 📊 Results")
                    st.dataframe(df, use_container_width=True)

            else:
                st.session_state.history.append({
                    "sender": "assistant",
                    "message": f"❌ Error {resp.status_code}: {resp.text}",
                    "time": datetime.datetime.now().strftime("%b %d, %I:%M %p")
                })

        except Exception as e:
            st.session_state.history.append({
                "sender": "assistant",
                "message": f"⚠️ Could not connect to webhook: {e}",
                "time": datetime.datetime.now().strftime("%b %d, %I:%M %p")
            })

        st.rerun()

# background
st.markdown("""
<style>
.stApp { background-color: lightgrey;}
</style>
""", unsafe_allow_html=True)
