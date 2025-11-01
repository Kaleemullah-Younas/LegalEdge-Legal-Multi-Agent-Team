import streamlit as st
from config import Settings
from core import KnowledgeManager, LegalTeam
from ui import get_header_style, get_subtitle_style, render_sidebar, render_analysis_section


st.set_page_config(
    page_title=f"{Settings.APP_TITLE} - AI Legal Assistant",
    page_icon=Settings.APP_ICON,
    layout=Settings.LAYOUT
)

st.markdown(get_header_style(), unsafe_allow_html=True)
st.markdown(get_subtitle_style(), unsafe_allow_html=True)

if "knowledge_manager" not in st.session_state:
    st.session_state.knowledge_manager = KnowledgeManager(
        collection=Settings.CHROMA_COLLECTION,
        path=Settings.CHROMA_PATH
    )

if "legal_team" not in st.session_state:
    st.session_state.legal_team = None

knowledge_manager = st.session_state.knowledge_manager

api_key, chunk_size, overlap, uploaded_file = render_sidebar(
    knowledge_manager,
    Settings.DEFAULT_CHUNK_SIZE,
    Settings.DEFAULT_OVERLAP
)

if api_key:
    Settings.set_api_key(api_key)

if knowledge_manager.has_knowledge_base():
    if st.session_state.legal_team is None:
        st.session_state.legal_team = LegalTeam(
            knowledge_manager.get_knowledge_base(),
            Settings.GEMINI_MODEL
        )
    
    render_analysis_section(st.session_state.legal_team)
else:
    st.info("👆 Please upload a legal document to begin analysis")

