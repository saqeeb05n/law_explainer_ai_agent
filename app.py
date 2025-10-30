import streamlit as st
from agent import explain_law

st.title("Law Explainr - AI Constitution Assistant")
query = st.text_input("Ask about a law or article:")

if st.button("Explain"):
    if query:
        with st.spinner("Analyzing..."):
            result = explain_law(query)
            st.subheader("🔹 Original Section")
            st.write(result["original"])
            st.subheader("🔹 AI Explanation")
            st.write(result["explanation"])
    else:
        st.warning("Please enter a query.")
