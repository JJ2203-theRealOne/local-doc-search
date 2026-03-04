import streamlit as st
from query import query_docs
from ingest import ingest_docs

st.title("Local Doc Search")
st.caption("Ask questions about your local .txt and .md files")

# Re-index button
if st.button("Re-index files"):
    with st.spinner("Indexing..."):
        ingest_docs()
    st.success("Files re-indexed successfully!")

# Query input
question = st.text_input("Ask a question:")

if question:
    with st.spinner("Searching..."):
        answer, sources = query_docs(question)

    st.markdown("### Answer")
    st.write(answer)

    st.markdown("### Sources")
    if sources:
        for source in sources:
            st.write(f"📄 {source}")
    else:
        st.write("No sources found.")