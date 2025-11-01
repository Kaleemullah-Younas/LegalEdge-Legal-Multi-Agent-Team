import streamlit as st
from typing import Tuple, Optional
from core import KnowledgeManager


def render_sidebar(knowledge_manager: KnowledgeManager, chunk_size_default: int, overlap_default: int) -> Tuple[Optional[str], int, int, Optional[object]]:
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        api_key = st.text_input(
            label="Enter your Google API Key:",
            type="password",
            help="Required for accessing Gemini AI models"
        )
        
        if api_key:
            st.success("✅ API key configured")
        else:
            st.warning("⚠️ Please enter your API key to proceed")
        
        chunk_size = st.number_input(
            "Chunk Size", 
            min_value=1, 
            max_value=5000, 
            value=chunk_size_default,
            help="Size of text chunks for processing"
        )
        
        overlap = st.number_input(
            "Overlap", 
            min_value=1, 
            max_value=1000, 
            value=overlap_default,
            help="Overlap between chunks for context preservation"
        )
        
        st.header("📄 Document Upload")
        uploaded_file = st.file_uploader(
            "Upload Legal Document (PDF)", 
            type=["pdf"],
            help="Upload contracts, agreements, or legal documents for analysis"
        )
        
        if uploaded_file:
            if uploaded_file.name not in knowledge_manager.processed_files:
                with st.spinner("⏳ Processing document..."):
                    try:
                        success = knowledge_manager.process_document(
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            chunk_size,
                            overlap
                        )
                        if success:
                            st.success("✅ Document processed successfully!")
                    except Exception as e:
                        st.error(f"❌ {e}")
        
        return api_key, chunk_size, overlap, uploaded_file


def render_analysis_section(legal_team):
    st.header("🔍 Legal Analysis")
    
    analysis_type = st.selectbox(
        "Choose Analysis Type:",
        ["Contract Review", "Legal Research", "Risk Assessment", "Compliance Check", "Custom Query"]
    )
    
    if analysis_type == "Custom Query":
        query = st.text_area("Enter your custom legal question:")
    else:
        predefined_queries = {
            "Contract Review": (
                "Analyze this document, contract, or agreement using all available data in the knowledge base. "
                "Identify key terms, obligations, and risks in detail."
            ),
            "Legal Research": (
                "Using all available data from the knowledge base, find relevant legal cases and precedents related to this document, contract, or agreement. "
                "Provide detailed references and sources."
            ),
            "Risk Assessment": (
                "Extract all data from the knowledge base and identify potential legal risks in this document, contract, or agreement. "
                "Detail specific risk areas and reference sections of the text."
            ),
            "Compliance Check": (
                "Evaluate this document, contract, or agreement for compliance with legal regulations using all available data from the knowledge base. "
                "Highlight any areas of concern and suggest corrective actions."
            ),
        }
        query = predefined_queries[analysis_type]
    
    if st.button("Analyze", type="primary"):
        if not query or query.strip() == "":
            st.warning("⚠️ Please enter a query.")
        else:
            with st.spinner("Analyzing document..."):
                response = legal_team.analyze(query)
                
                tabs = st.tabs(["📑 Analysis", "📌 Key Points", "📋 Recommendations"])
                
                with tabs[0]:
                    st.markdown(response.content)
                
                with tabs[1]:
                    key_points_resp = legal_team.get_key_points(response.content)
                    st.markdown(key_points_resp.content)
                
                with tabs[2]:
                    rec_resp = legal_team.get_recommendations(response.content)
                    st.markdown(rec_resp.content)

