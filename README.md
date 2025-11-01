# ⚖️ LegalEdge AI

**Advanced AI-Powered Legal Document Analysis Platform**

LegalEdge is an intelligent legal assistance platform designed to empower law firms and legal professionals with automated contract analysis, risk assessment, and compliance monitoring capabilities. Built on cutting-edge AI technology, LegalEdge serves as a digital team member that handles repetitive legal tasks, allowing lawyers to focus on high-value strategic work.

---

## 🎯 Vision

LegalEdge aims to transform legal practice by providing trustworthy, scalable AI-backed assistance that:
- Automates document intake and analysis
- Delivers structured insights with risk flagging
- Maintains complete data control through local deployment
- Offers an intuitive interface for legal professionals
- Serves as a platform for continuous improvement

---

## ✨ Key Features

### 🤖 Multi-Agent AI Team
- **Legal Advisor** - Researches relevant cases, regulations, and precedents
- **Contract Analyst** - Reviews contracts and identifies key clauses and obligations
- **Legal Strategist** - Assesses risks and provides strategic recommendations
- **Team Lead** - Integrates insights into comprehensive legal reports

### 📋 Analysis Capabilities
- **Contract Review** - Identify key terms, obligations, and potential risks
- **Legal Research** - Find relevant case law and regulatory references
- **Risk Assessment** - Detect compliance risks and liability exposures
- **Compliance Check** - Evaluate regulatory adherence and flag concerns

### 🔒 Security & Control
- **Local Deployment** - Run entirely on your infrastructure
- **Data Privacy** - Documents never leave your controlled environment
- **Audit Trail** - Complete logging of all analyses and actions

---

## 🏗️ Architecture

The application follows a clean, modular architecture:

```
legaledge/
├── app.py                    # Main application entry point
├── config/                   # Configuration management
│   ├── __init__.py
│   └── settings.py          # Application settings and constants
├── core/                     # Core business logic
│   ├── __init__.py
│   ├── knowledge_manager.py # Document processing and knowledge base
│   └── legal_agents.py      # AI agent definitions and orchestration
├── ui/                       # User interface components
│   ├── __init__.py
│   ├── components.py        # Reusable UI components
│   └── styles.py            # Styling and branding
├── tmp/                      # Temporary files and vector database
└── requirements.txt          # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- Google API Key (for Gemini AI models)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/legaledge.git
   cd legaledge
   ```

2. **Create and activate a virtual environment**
   
   **Windows:**
   ```bash
   python -m venv env
   env\Scripts\activate
   ```
   
   **macOS/Linux:**
   ```bash
   python3 -m venv env
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Obtain a Google API Key**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create or select a project
   - Generate an API key for Gemini models

### Running the Application

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Access the interface**
   - Open your browser and navigate to `http://localhost:8501`

3. **Configure the application**
   - Enter your Google API Key in the sidebar
   - Adjust chunk size and overlap settings if needed (defaults are recommended)

4. **Upload and analyze documents**
   - Upload a legal document (PDF format)
   - Select an analysis type or enter a custom query
   - Review the detailed analysis, key points, and recommendations

---

## 📖 Usage Guide

### Uploading Documents

1. Click on "Upload Legal Document (PDF)" in the sidebar
2. Select your contract, agreement, or legal document
3. Wait for the processing confirmation

### Running Analysis

1. Choose from predefined analysis types:
   - **Contract Review** - Comprehensive contract analysis
   - **Legal Research** - Case law and precedent research
   - **Risk Assessment** - Risk identification and evaluation
   - **Compliance Check** - Regulatory compliance verification
   - **Custom Query** - Ask specific legal questions

2. Click "Analyze" to initiate the AI team analysis

3. Review results across three tabs:
   - **Analysis** - Detailed findings from all agents
   - **Key Points** - Summary of critical legal points
   - **Recommendations** - Actionable legal advice

### Configuring Processing Parameters

- **Chunk Size** (default: 1000) - Size of text segments for analysis
- **Overlap** (default: 200) - Context preservation between chunks
- Adjust these values based on document complexity and length

---

## 🛠️ Technology Stack

- **Frontend:** Streamlit (Web-based UI)
- **AI Framework:** Agno (Multi-agent orchestration)
- **Language Models:** Google Gemini 2.0 Flash
- **Vector Database:** ChromaDB (Local storage)
- **Embeddings:** Google Gemini Embedder
- **Search Tools:** DuckDuckGo (External legal research)
- **Document Processing:** PDF Reader with intelligent chunking

---

## 📦 Dependencies

Key Python packages (see `requirements.txt` for complete list):
- `streamlit` - Web application framework
- `agno` - AI agent framework
- `chromadb` - Vector database for semantic search
- `pypdf` - PDF document processing
- `duckduckgo-search` - Web search capabilities

---

## 🔧 Configuration

### Environment Variables

The application uses the following environment variable:
- `GOOGLE_API_KEY` - Your Google API key (set via UI or environment)

### Application Settings

Edit `config/settings.py` to customize:
- Model selection
- Database paths
- Default parameters
- UI branding

---

## 🌐 Deployment Options

### Local Deployment (Recommended for Data Security)

Run on an internal server or workstation:
```bash
streamlit run app.py --server.address localhost --server.port 8501
```

### Network Deployment (Internal Firm Access)

Allow access from other machines on your network:
```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

**Note:** Ensure proper firewall and security configurations for network deployments.

---

## 🤝 Contributing

This is a client project. For contributions or issues, please contact the development team directly.

---

## 📄 License

Proprietary software. All rights reserved.

---

## 🆘 Support & Contact

For technical support, feature requests, or questions:
- Email: [your-email@example.com]
- Documentation: [link-to-detailed-docs]

---

## 🔮 Roadmap

### Phase 1 (Current)
- ✅ Contract analysis agent
- ✅ Multi-agent collaboration
- ✅ Local deployment support

### Phase 2 (Planned)
- 📋 Advanced risk dashboard
- 📋 Multi-document comparison
- 📋 Export to PDF/Word reports

### Phase 3 (Future)
- 📋 Cloud deployment option
- 📋 Client portal access
- 📋 Integration with document management systems
- 📋 Custom agent training

---

## 🙏 Acknowledgments

Built with state-of-the-art AI technology to serve the legal profession. LegalEdge is designed by legal professionals, for legal professionals.

---

**LegalEdge** - Empowering Legal Excellence Through AI

