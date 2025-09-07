import asyncio
import streamlit as st

from dotenv import load_dotenv

st.set_page_config(
    page_title="IBM LinuxONE 5 RAG Showcase",
    page_icon=":honeybee:",
    layout="wide"
)

load_dotenv(override=True)

with open("./assets/styles.css") as f:
	st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if 'event_loop' not in st.session_state:
    st.session_state.event_loop = asyncio.new_event_loop()

with st.sidebar:
    st.image("img/ibm-chassis-side.jpg")
    st.caption("<p class='m-0 p-0'>IBM LinuxONE 5</p>", unsafe_allow_html=True)
    st.header("RAG Demo")
    st.markdown("")
    st.caption("""
        This demo showcases a Retrival-Augmented Generation (RAG) workflow that
        utilises the IBM Telum II processor and zAIU co-processor accelerator
        with the IBM LinuxONE 5 Mainframe to run Generative Artificial
        Intelligence (GenAI) workloads.
    """)

    st.write("""
        :blue-badge[zAIU Accelerated]
        :red-badge[IBM Telum II]
    """)
