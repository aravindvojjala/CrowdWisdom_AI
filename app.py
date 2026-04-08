# import streamlit as st
# import requests
# import subprocess
# import time
#
# # Start FastAPI if not running
# def start_fastapi():
#     try:
#         requests.get("http://127.0.0.1:8000")
#     except:
#         st.warning("Starting backend server...")
#         # subprocess.Popen(["uvicorn", "main:app", "--port", "8000"])
#         subprocess.Popen(
#             ["python", "-m", "uvicorn", "main:app", "--port", "8000"],
#             stdout=subprocess.DEVNULL,
#             stderr=subprocess.DEVNULL
#         )
#         time.sleep(3)  # wait for server to start
#
# start_fastapi()
#
# st.set_page_config(page_title="Trading AI Agent", layout="wide")
#
# st.title("📊 CrowdWisdom Trading AI")
#
# query = st.text_input("Ask something:", "Best NBA traders")
#
# if st.button("Analyze"):
#     with st.spinner("Analyzing markets..."):
#         try:
#             res = requests.get("http://127.0.0.1:8000/ask",
#                 params={"q": query})
#
#             if res.status_code == 200:
#                 data = res.json()
#
#                 st.subheader("🧠 Recommendation")
#                 st.write(data["recommendation"])
#
#                 st.subheader("📈 Traders")
#                 st.json(data["traders"])
#             else:
#                 st.error(f"API Error: {res.status_code}")
#
#         except Exception as e:
#             st.error(f"Error: {e}")

import streamlit as st
import requests

# ✅ MUST be first Streamlit command
st.set_page_config(page_title="CrowdWisdom AI", layout="wide")

# ---------- Premium UI ----------
st.markdown("""
    <h1 style='text-align: center; color: #4CAF50;'>
    🤖 CrowdWisdom AI Trading Agent
    </h1>
""", unsafe_allow_html=True)

# ---------- Backend Check ----------
API_URL = "http://127.0.0.1:8000"

try:
    res = requests.get(API_URL)
    backend_up = res.status_code == 200
except:
    backend_up = False

# ---------- UI Logic ----------
if not backend_up:
    st.error("❌ Backend not running. Please start FastAPI server first.")
    st.code("uvicorn main:app --reload")
else:
    st.success("✅ Backend connected")

    # Input
    query = st.text_input("🔍 Enter your query", "Best NBA traders")

    # Button
    if st.button("🚀 Analyze Market"):
        with st.spinner("Analyzing traders & market signals..."):
            try:
                res = requests.get(
                    f"{API_URL}/ask",
                    params={"q": query}
                )

                if res.status_code == 200:
                    data = res.json()

                    # Recommendation
                    st.markdown("## 🧠 Recommendation")
                    st.success(data["recommendation"]["raw"])

                    # Traders
                    st.markdown("## 📊 Traders Data")
                    st.json(data["traders"])

                else:
                    st.error(f"API Error: {res.status_code}")

            except Exception as e:
                st.error(f"Error: {e}")


# # ---------- Input ----------
# query = st.text_input("🔍 Enter your query", "Best NBA traders")
#
#
# # ---------- Button ----------
# if st.button("🚀 Analyze Market"):
#     with st.spinner("Analyzing traders & market signals..."):
#         try:
#             res = requests.get(
#                 "http://127.0.0.1:8000/ask",
#                 params={"q": query}
#             )
#
#             if res.status_code == 200:
#                 data = res.json()
#
#                 # ✅ Recommendation
#                 st.markdown("## 🧠 Recommendation")
#                 st.success(data["recommendation"]["raw"])
#
#                 # ✅ Traders
#                 st.markdown("## 📊 Traders Data")
#                 st.json(data["traders"])
#
#             else:
#                 st.error(f"API Error: {res.status_code}")
#
#         except Exception as e:
#             st.error(f"Error: {e}")