# LegalEdge Setup Guide

## Quick Start

### 1. Environment Setup

```bash
# Navigate to project directory
cd legaledge

# Create virtual environment
python -m venv env

# Activate virtual environment
# Windows:
env\Scripts\activate
# macOS/Linux:
source env/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. API Key Configuration

1. Get your Google API Key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Launch the application (see step 3)
3. Enter the API key in the sidebar when prompted

### 3. Run Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

---

## Project Structure

```
legaledge/
│
├── app.py                      # Main application entry point
│
├── config/                     # Configuration module
│   ├── __init__.py
│   └── settings.py            # App settings, constants, API configuration
│
├── core/                       # Core business logic
│   ├── __init__.py
│   ├── knowledge_manager.py   # Document processing & vector DB management
│   └── legal_agents.py        # AI agents (Legal Advisor, Contract Analyst, etc.)
│
├── ui/                         # User interface components
│   ├── __init__.py
│   ├── components.py          # Sidebar, analysis section, and UI elements
│   └── styles.py              # CSS styling and branding
│
├── tmp/                        # Temporary files & ChromaDB storage
│   └── chromadb/              # Vector database storage (auto-generated)
│
├── requirements.txt            # Python dependencies
├── README.md                   # Main documentation
├── SETUP.md                    # This file
└── .gitignore                 # Git ignore rules
```

---

## Module Overview

### `config/settings.py`
- Centralized configuration
- API key management
- Default parameters (chunk size, overlap, model selection)
- Database paths

### `core/knowledge_manager.py`
- Document upload and processing
- PDF parsing with chunking
- Vector database integration
- Knowledge base management

### `core/legal_agents.py`
- AI agent definitions (Legal Advisor, Contract Analyst, Legal Strategist, Team Lead)
- Agent orchestration and collaboration
- Query processing and response generation

### `ui/components.py`
- Sidebar rendering (API config, document upload)
- Analysis section (query input, results display)
- Reusable UI components

### `ui/styles.py`
- Custom CSS styling
- LegalEdge branding
- Header and subtitle formatting

### `app.py`
- Application initialization
- Session state management
- Component orchestration
- Main execution flow

---

## Troubleshooting

### Issue: "Module not found" error
**Solution:** Ensure virtual environment is activated and dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: ChromaDB errors
**Solution:** Delete the `tmp/chromadb` folder and restart the application
```bash
rm -rf tmp/chromadb  # macOS/Linux
rmdir /s tmp\chromadb  # Windows
```

### Issue: API key not working
**Solution:** Verify your API key is valid and has Gemini API access enabled

### Issue: Document not processing
**Solution:** Ensure the uploaded file is a valid PDF and not corrupted

---

## Development

### Adding New Features

1. **New Agent:** Add agent definition in `core/legal_agents.py`
2. **New Analysis Type:** Update predefined queries in `ui/components.py`
3. **Configuration:** Modify settings in `config/settings.py`
4. **UI Changes:** Update components in `ui/components.py` or styles in `ui/styles.py`

### Code Style

- Keep functions focused and single-purpose
- Use type hints for function parameters and return values
- Add comments only where logic is complex or non-obvious
- Follow modular design principles

---

## Production Deployment

### Security Considerations

1. Never commit API keys to version control
2. Use environment variables for sensitive data
3. Implement user authentication if deploying on network
4. Regular security audits of dependencies
5. Backup ChromaDB data regularly

### Performance Optimization

1. Adjust chunk size based on document length
2. Monitor ChromaDB size and clean old entries
3. Consider caching for frequently accessed documents
4. Scale infrastructure based on usage

---

## Support

For issues or questions, refer to the main README.md or contact the development team.

