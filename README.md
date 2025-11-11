# Agentic AI Curriculum Designer

An intelligent AI-powered system that assists educators in rapidly updating and modernizing academic curricula using LangChain for research analysis and CrewAI for multi-agent collaboration.

## 🎯 Overview

The Agentic AI Curriculum Designer leverages advanced AI technologies to help educators:

- **Analyze** existing course materials, academic objectives, and student outcomes
- **Synthesize** current research and emerging technologies using LangChain
- **Collaborate** across specialized AI agents to design updated modules and assessments
- **Recommend** curriculum enhancements aligned with industry demands and educational standards
- **Ensure Relevance** by suggesting innovative tools, methods, and technologies

## 🏗️ Architecture

### Core Components

1. **LangChain Tools** (`tools/research_tools.py`)
   - Research Analyzer: Analyzes academic content and research papers
   - Content Synthesizer: Synthesizes research into educational content
   - Industry Trend Analyzer: Analyzes market trends and job demands
   - Curriculum Gap Analyzer: Identifies gaps in existing curricula

2. **CrewAI Agents** (`agents/curriculum_agents.py`)
   - Subject Matter Expert: Provides deep domain expertise
   - Instructional Designer: Optimizes learning experiences
   - Industry Trend Analyst: Ensures market alignment
   - Curriculum Coordinator: Orchestrates the development process

3. **Analysis Modules**
   - Curriculum Analyzer: Processes existing materials and objectives
   - Content Synthesizer: Integrates research and creates structured content

4. **Main Application** (`main.py`)
   - Streamlit-based web interface
   - Orchestrates all components
   - Provides user-friendly interaction

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Git (for cloning the repository)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AGENTIC.AI
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit .env and add your OpenAI API key
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run main.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:8501`

## 📖 Usage Guide

### 1. Curriculum Analysis

1. Navigate to the "Curriculum Analysis" page
2. Upload your existing curriculum documents or enter information manually
3. Specify learning objectives, target audience, and duration
4. Choose analysis depth and focus areas
5. Click "Analyze Curriculum" to start the analysis

### 2. Content Synthesis

1. Go to the "Content Synthesis" page
2. Select relevant research topics for your curriculum
3. Choose synthesis depth and content type
4. Configure synthesis options (technology integration, assessments, etc.)
5. Click "Synthesize Content" to generate enhanced content

### 3. Multi-Agent Collaboration

1. Visit the "Multi-Agent Collaboration" page
2. Select which AI agents to include in the collaboration
3. Choose collaboration type and focus areas
4. Configure output format and iteration limits
5. Click "Start Agent Collaboration" to begin the process

### 4. Results & Export

1. Go to the "Results & Export" page
2. Review analysis summaries and results
3. Export reports, curriculum data, or synthesized content
4. Download files for implementation

## 🤖 AI Agents

### Subject Matter Expert Agent
- **Role**: Provides deep expertise in specific academic domains
- **Capabilities**: Content accuracy, research analysis, gap identification
- **Tools**: Research Analyzer, Curriculum Gap Analyzer

### Instructional Designer Agent
- **Role**: Designs effective learning experiences and pedagogical approaches
- **Capabilities**: Learning experience optimization, assessment design, technology integration
- **Tools**: Content Synthesizer

### Industry Trend Analyst Agent
- **Role**: Analyzes market trends and ensures industry alignment
- **Capabilities**: Market analysis, skill gap identification, job market insights
- **Tools**: Industry Trend Analyzer

### Curriculum Coordinator Agent
- **Role**: Orchestrates the curriculum development process
- **Capabilities**: Project management, integration, implementation planning
- **Tools**: All available tools

## 🔧 Configuration

### Environment Variables

```bash
# Required
OPENAI_API_KEY=your_openai_api_key_here

# Optional
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_CSE_ID=your_google_custom_search_engine_id_here
DEBUG=True
LOG_LEVEL=INFO
```

### Model Settings

The application uses GPT-4 Turbo by default. You can modify model settings in `config.py`:

```python
DEFAULT_MODEL = "gpt-4-turbo-preview"
TEMPERATURE = 0.7
MAX_TOKENS = 4000
```

## 📁 Project Structure

```
AGENTIC.AI/
├── agents/
│   └── curriculum_agents.py      # CrewAI agents
├── tools/
│   └── research_tools.py         # LangChain tools
├── data/                         # Input data directory
├── output/                       # Generated outputs
├── templates/                    # Template files
├── config.py                     # Configuration settings
├── curriculum_analyzer.py        # Curriculum analysis module
├── content_synthesizer.py        # Content synthesis module
├── main.py                       # Main Streamlit application
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🎓 Example Use Cases

### 1. Computer Science Curriculum Modernization
- **Input**: Traditional CS curriculum with outdated programming languages
- **Process**: AI agents analyze current industry trends, research new technologies
- **Output**: Modernized curriculum with Python, cloud computing, and AI/ML integration

### 2. Business Education Enhancement
- **Input**: Traditional business curriculum
- **Process**: Industry analysis identifies digital transformation needs
- **Output**: Enhanced curriculum with digital marketing, data analytics, and e-commerce

### 3. Healthcare Education Update
- **Input**: Medical curriculum requiring technology integration
- **Process**: Research analysis identifies telemedicine and AI in healthcare trends
- **Output**: Updated curriculum with digital health tools and AI applications

## 🔍 Features

### Research Analysis
- Academic paper analysis and trend identification
- Content gap analysis and improvement recommendations
- Industry trend analysis and skill requirement mapping

### Content Synthesis
- Learning module creation with structured content
- Assessment strategy design with rubrics and criteria
- Technology integration recommendations

### Multi-Agent Collaboration
- Specialized AI agents working together
- Coordinated workflows for comprehensive analysis
- Holistic curriculum enhancement recommendations

### Export Capabilities
- JSON export for all analysis results
- Structured curriculum data for implementation
- Detailed reports for stakeholders

## 🛠️ Development

### Adding New Tools

1. Create a new tool class in `tools/research_tools.py`
2. Inherit from `BaseTool` and implement the `_run` method
3. Add the tool to the `RESEARCH_TOOLS` registry
4. Update agent configurations to use the new tool

### Adding New Agents

1. Create a new agent class in `agents/curriculum_agents.py`
2. Define role, goal, backstory, and tools
3. Add the agent to crew configurations
4. Update the main application to include the new agent

### Customizing Analysis

1. Modify prompts in the respective modules
2. Adjust model parameters in `config.py`
3. Update analysis logic in the analyzer classes
4. Test changes with sample data

## 📊 Performance Considerations

- **API Costs**: The application uses OpenAI's GPT-4 API, which incurs costs per request
- **Processing Time**: Complex analyses may take several minutes to complete
- **Rate Limits**: Be aware of OpenAI's rate limits for API requests
- **Memory Usage**: Large curriculum documents may require significant memory

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

1. Check the documentation and examples
2. Review the issue tracker for known problems
3. Create a new issue with detailed information
4. Contact the development team

## 🔮 Future Enhancements

- Integration with Learning Management Systems (LMS)
- Support for additional file formats (PDF, DOCX)
- Real-time collaboration features
- Advanced analytics and reporting
- Integration with academic databases
- Multi-language support
- Mobile application interface

## 🙏 Acknowledgments

- OpenAI for providing the GPT-4 API
- LangChain for the powerful LLM framework
- CrewAI for the multi-agent collaboration system
- Streamlit for the web application framework
- The educational community for inspiration and feedback



