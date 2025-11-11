# System Architecture - Agentic AI Curriculum Designer

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Streamlit Web Interface                      │
│                         (main.py)                              │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                Application Orchestrator                         │
│              (CurriculumDesignerApp)                           │
└─────────────────────┬───────────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
┌───────▼──────┐ ┌───▼────┐ ┌──────▼──────┐
│   Curriculum │ │Content │ │   Multi-    │
│   Analyzer   │ │Synthesizer│ │Agent      │
│              │ │        │ │Collaboration│
└───────┬──────┘ └───┬────┘ └──────┬──────┘
        │            │             │
        └────────────┼─────────────┘
                     │
┌────────────────────▼───────────────────────────────────────────┐
│                    LangChain Tools                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌──────────┐ │
│  │  Research   │ │  Content    │ │  Industry   │ │Curriculum│ │
│  │  Analyzer   │ │ Synthesizer │ │   Trend     │ │   Gap    │ │
│  │             │ │             │ │  Analyzer   │ │ Analyzer │ │
│  └─────────────┘ └─────────────┘ └─────────────┘ └──────────┘ │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                    CrewAI Agents                                │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌──────────┐ │
│  │   Subject   │ │Instructional│ │  Industry   │ │Curriculum│ │
│  │   Matter    │ │  Designer   │ │   Trend     │ │Coordinator│ │
│  │   Expert    │ │             │ │  Analyst    │ │          │ │
│  └─────────────┘ └─────────────┘ └─────────────┘ └──────────┘ │
└─────────────────────┬───────────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────────┐
│                    OpenAI GPT-4                                │
│              (Language Model Backend)                          │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

### 1. Curriculum Analysis Flow
```
User Input → Curriculum Analyzer → LangChain Tools → OpenAI GPT-4 → Structured Analysis
```

### 2. Content Synthesis Flow
```
Research Data → Content Synthesizer → LangChain Tools → OpenAI GPT-4 → Learning Modules
```

### 3. Multi-Agent Collaboration Flow
```
User Request → CrewAI Orchestrator → Specialized Agents → LangChain Tools → OpenAI GPT-4 → Comprehensive Recommendations
```

## 🧩 Component Details

### Frontend Layer
- **Streamlit Web Interface**: User-friendly web application
- **Multi-page Navigation**: Home, Analysis, Synthesis, Collaboration, Results
- **File Upload Support**: PDF, DOCX, TXT files
- **Real-time Feedback**: Progress indicators and status updates

### Application Layer
- **CurriculumDesignerApp**: Main application orchestrator
- **Session Management**: State management across pages
- **Export Functionality**: JSON export for all results
- **Error Handling**: Graceful error handling and user feedback

### Analysis Layer
- **CurriculumAnalyzer**: Processes existing curriculum materials
- **ContentSynthesizer**: Creates new educational content
- **Data Structures**: Structured objects for curriculum components

### AI Tools Layer (LangChain)
- **ResearchAnalyzer**: Analyzes academic content and research
- **ContentSynthesizer**: Synthesizes research into educational content
- **IndustryTrendAnalyzer**: Analyzes market trends and demands
- **CurriculumGapAnalyzer**: Identifies gaps in existing curricula

### AI Agents Layer (CrewAI)
- **SubjectMatterExpert**: Domain expertise and content accuracy
- **InstructionalDesigner**: Learning experience optimization
- **IndustryTrendAnalyst**: Market alignment and skill gaps
- **CurriculumCoordinator**: Project management and integration

### Backend Layer
- **OpenAI GPT-4**: Language model for all AI operations
- **Configuration Management**: Environment variables and settings
- **File System**: Input/output file management

## 🔧 Technology Stack

### Core Technologies
- **Python 3.8+**: Main programming language
- **Streamlit**: Web application framework
- **LangChain**: LLM framework and tooling
- **CrewAI**: Multi-agent collaboration framework
- **OpenAI GPT-4**: Language model backend

### Supporting Libraries
- **Pydantic**: Data validation and settings
- **Pandas**: Data manipulation and analysis
- **JSON**: Data serialization and storage
- **Requests**: HTTP client for API calls
- **BeautifulSoup4**: Web scraping capabilities

## 📊 Data Models

### Core Data Structures
```python
@dataclass
class LearningObjective:
    id: str
    description: str
    level: str  # Bloom's taxonomy
    domain: str  # cognitive, affective, psychomotor
    assessment_method: str
    prerequisites: List[str]

@dataclass
class CourseModule:
    id: str
    title: str
    description: str
    learning_objectives: List[LearningObjective]
    content_topics: List[str]
    duration_hours: float
    assessment_methods: List[str]
    resources: List[str]

@dataclass
class Curriculum:
    title: str
    description: str
    target_audience: str
    duration_weeks: int
    modules: List[CourseModule]
    overall_objectives: List[LearningObjective]
    prerequisites: List[str]
    assessment_strategy: str
```

## 🔄 Workflow Patterns

### 1. Sequential Processing
- Curriculum Analysis → Content Synthesis → Agent Collaboration
- Each step builds upon the previous results

### 2. Parallel Processing
- Multiple agents can work simultaneously on different aspects
- Research analysis and industry trends can be processed in parallel

### 3. Iterative Refinement
- Agents can iterate and refine their outputs
- Multiple rounds of collaboration for comprehensive results

## 🛡️ Security & Privacy

### Data Handling
- No persistent storage of user data
- All processing happens in memory
- API keys stored as environment variables
- Local file processing only

### API Security
- OpenAI API key required for functionality
- Rate limiting handled by OpenAI
- No sensitive data sent to external services

## 📈 Scalability Considerations

### Performance Optimization
- Lazy loading of components
- Efficient data structures
- Minimal API calls
- Caching of results in session state

### Resource Management
- Memory-efficient processing
- Configurable model parameters
- Timeout handling for long operations
- Graceful degradation on errors

## 🔮 Extension Points

### Adding New Tools
1. Create new tool class inheriting from BaseTool
2. Implement _run method with specific functionality
3. Add to RESEARCH_TOOLS registry
4. Update agent configurations

### Adding New Agents
1. Create new agent class with role, goal, backstory
2. Define tools and capabilities
3. Add to crew configurations
4. Update main application interface

### Customizing Analysis
1. Modify prompts in respective modules
2. Adjust model parameters in config.py
3. Update analysis logic in analyzer classes
4. Test with sample data

This architecture provides a robust, scalable foundation for AI-powered curriculum development with clear separation of concerns and extensibility for future enhancements.



