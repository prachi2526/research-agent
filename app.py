import streamlit as st
from main import build_graph

st.set_page_config(
    page_title="Research Agent",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 Multi-Agent Research Assistant")
st.caption("Powered by LangGraph · Llama 3.3 · Tavily")

query = st.text_input(
    "Enter your research question",
    placeholder="e.g. What are the risks in the Indian EV market?",
    key="main_query"
)

if st.button("Generate Report", type="primary"):
    if not query:
        st.warning("Please enter a question first.")
    else:
        with st.spinner("Running research agents..."):
            app = build_graph()
            initial_state = {
                "query": query,
                "tasks": [],
                "sources": [],
                "summary": "",
                "report": "",
                "status": "planning"
            }
            result = app.invoke(initial_state)

        with st.expander("📋 Research plan", expanded=False):
            for task in result["tasks"]:
                st.write(task)

        with st.expander("🌐 Sources found", expanded=False):
            for source in result["sources"]:
                lines = source.split("\n")
                for line in lines:
                    if line.startswith("URL:"):
                        url = line.replace("URL:", "").strip()
                        st.markdown(f"- [{url}]({url})")
                        break

        st.divider()
        st.subheader("📄 Research Report")
        st.markdown(result["report"])
