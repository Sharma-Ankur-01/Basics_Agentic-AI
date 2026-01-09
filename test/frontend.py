import streamlit as st
import requests

st.set_page_config(page_title="Agentic Ticket Resolver", layout="wide")

st.title("🎫 Agentic Support Ticket Resolver")
st.markdown("Powered by **Llama 3.2:1b** and **Ollama**")

query = st.text_area("Enter Support Ticket Description:", placeholder="e.g., User is asking how to reset their password.")

if st.button("Resolve Ticket"):
    if query:
        with st.spinner("Agent is reasoning and searching knowledge base..."):
            try:
                res = requests.post("http://localhost:8000/resolve", json={"query": query})
                resolution = res.json().get("resolution")
                
                st.subheader("Resolution Plan:")
                st.success(resolution)
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")
    else:
        st.warning("Please enter a ticket query.")

# ollama pull llama3.2:1b
# ollama pull nomic-embed-text

# Terminal 1 (Backend): python backend.py
# Terminal 2 (Frontend): streamlit run frontend.py