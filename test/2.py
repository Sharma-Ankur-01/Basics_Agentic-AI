import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# def dashboard_ui():
    # Sidebar Navigation
with st.sidebar.header("Knowledge Base Upload"):
    uploaded_file = st.sidebar.file_uploader("Upload knowledge base CSV", type=["csv"])
    #     if uploaded_file:
    #         kb = pd.read_csv(uploaded_file)
    #     else:
    #         st.sidebar.info("No file uploaded. Using default sample knowledge base.")
    #         kb = pd.read_csv("knowledge_base_sample.csv")

    
st.markdown("<h1>🎫 Smart Ticket Analysis</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: white;'>Upload ticket details or files to automatically categorize and find solutions.</p>", unsafe_allow_html=True)
        
col_main, col_res = st.columns([1.5, 1])
        
with col_main:
    st.subheader("📝 New Ticket Entry")
    ticket_text = st.text_area("Description", placeholder="Type the user issue here...")

    analyze_btn = st.button("🚀 Analyze Ticket", use_container_width=True)

if analyze_btn:
    if not ticket_text:
        st.warning("Please enter a ticket description.")
    else:
        with st.spinner("🤖 AI processing in progress..."):
            try:
                final_content = ticket_text

                # API Calls
                cat_response = requests.post(f"{API_URL}/categorize", json={"content": final_content})
                cat_result = cat_response.json().get("result", "Error")

                rec_response = requests.post(f"{API_URL}/recommend", json={"content": final_content})
                recommendations = rec_response.json().get("recommendations", [])
                    
                # Display Results
                with col_res:
                    st.markdown("### 🔍 Analysis Results")
                    st.markdown(f"**Classification:**\n\n`{cat_result}`")
                    st.divider()
                    st.markdown("**📚 Recommendations:**")
                    if recommendations:
                        for idx, rec in enumerate(recommendations, 1):
                            st.info(f"{idx}. {rec}")
                    else:
                        st.warning("No matches found.")
            except requests.exceptions.ConnectionError:
                st.error("❌ Could not connect to the Backend API.")
