# Setup Guide - Agentic AI Curriculum Designer

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- OpenAI API key
- Git (optional, for version control)

### Installation Steps

1. **Set up your OpenAI API key**
   ```bash
   # Windows
   set OPENAI_API_KEY=your_api_key_here
   
   # Linux/Mac
   export OPENAI_API_KEY=your_api_key_here
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the application**
   
   **Option A: Use the startup script (Recommended)**
   ```bash
   # Windows
   start.bat
   
   # Linux/Mac
   ./start.sh
   ```
   
   **Option B: Manual start**
   ```bash
   streamlit run main.py
   ```

4. **Access the application**
   Open your browser and go to: `http://localhost:8501`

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
│   └── sample_curriculum.json    # Example curriculum
├── config.py                     # Configuration settings
├── curriculum_analyzer.py        # Curriculum analysis module
├── content_synthesizer.py        # Content synthesis module
├── main.py                       # Main Streamlit application
├── example_usage.py              # Usage examples
├── run.py                        # Python startup script
├── start.bat                     # Windows startup script
├── start.sh                      # Linux/Mac startup script
├── requirements.txt              # Python dependencies
├── README.md                     # Main documentation
└── SETUP_GUIDE.md               # This file
```

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY` (Required): Your OpenAI API key
- `GOOGLE_API_KEY` (Optional): For enhanced search capabilities
- `GOOGLE_CSE_ID` (Optional): Google Custom Search Engine ID
- `DEBUG` (Optional): Set to "True" for debug mode
- `LOG_LEVEL` (Optional): Logging level (INFO, DEBUG, ERROR)

### Model Settings
Edit `config.py` to customize:
- Model type (default: "gpt-4-turbo-preview")
- Temperature (default: 0.7)
- Max tokens (default: 4000)

## 🎯 Usage Examples

### 1. Basic Curriculum Analysis
1. Go to "Curriculum Analysis" page
2. Enter course title: "Introduction to Data Science"
3. Select target audience: "Undergraduate Students"
4. Enter learning objectives
5. Click "Analyze Curriculum"

### 2. Content Synthesis
1. Go to "Content Synthesis" page
2. Select research topics: ["Machine Learning", "Data Visualization"]
3. Choose content type: "Learning Module"
4. Click "Synthesize Content"

### 3. Multi-Agent Collaboration
1. Go to "Multi-Agent Collaboration" page
2. Select all agents
3. Choose collaboration type: "Curriculum Modernization"
4. Click "Start Agent Collaboration"

## 🧪 Testing

Run the example script to test functionality:
```bash
python example_usage.py
```

This will run through all major features without requiring the web interface.

## 🐛 Troubleshooting

### Common Issues

1. **"OPENAI_API_KEY not set" error**
   - Make sure you've set the environment variable
   - Restart your terminal/command prompt after setting it

2. **Import errors**
   - Run `pip install -r requirements.txt`
   - Make sure you're using Python 3.8 or higher

3. **Streamlit not found**
   - Install Streamlit: `pip install streamlit`
   - Or reinstall all requirements: `pip install -r requirements.txt`

4. **Port 8501 already in use**
   - Stop other Streamlit applications
   - Or use a different port: `streamlit run main.py --server.port 8502`

### Getting Help

1. Check the README.md for detailed documentation
2. Run `python example_usage.py` to test functionality
3. Check the console output for error messages
4. Ensure all environment variables are set correctly

## 🔄 Updates

To update the application:
1. Pull latest changes (if using git)
2. Update dependencies: `pip install -r requirements.txt --upgrade`
3. Restart the application

## 📊 Performance Tips

1. **API Costs**: The application uses OpenAI's GPT-4 API
   - Monitor your usage in the OpenAI dashboard
   - Consider using GPT-3.5-turbo for testing (modify config.py)

2. **Processing Time**: Complex analyses may take several minutes
   - Be patient during agent collaboration
   - Consider reducing analysis depth for faster results

3. **Memory Usage**: Large documents may require significant memory
   - Close other applications if needed
   - Consider processing smaller sections at a time

## 🎓 Next Steps

1. **Explore the Interface**: Familiarize yourself with all pages
2. **Upload Sample Data**: Try the sample curriculum template
3. **Run Examples**: Execute the example_usage.py script
4. **Customize**: Modify prompts and settings for your needs
5. **Integrate**: Use the exported results in your curriculum development

## 📞 Support

For issues and questions:
1. Check this setup guide
2. Review the main README.md
3. Test with the example script
4. Check console output for errors

Happy curriculum designing! 🎓✨



