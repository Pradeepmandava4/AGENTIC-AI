"""
Example usage of the Agentic AI Curriculum Designer
"""
import os
import json
from config import Config
from curriculum_analyzer import CurriculumAnalyzer
from content_synthesizer import ContentSynthesizer
from agents.curriculum_agents import CurriculumAgents
from tools.research_tools import RESEARCH_TOOLS


def example_curriculum_analysis():
    """Example of analyzing an existing curriculum"""
    print("🔍 Example: Curriculum Analysis")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = CurriculumAnalyzer()
    
    # Sample learning objectives
    objectives_text = """
    Students will be able to analyze datasets using statistical methods and interpret results.
    Students will be able to create effective data visualizations using modern tools.
    Students will be able to apply machine learning algorithms to solve real-world problems.
    Students will be able to communicate data insights effectively to stakeholders.
    """
    
    # Analyze objectives
    objectives = analyzer.analyze_learning_objectives(objectives_text)
    
    print(f"✅ Analyzed {len(objectives)} learning objectives:")
    for i, obj in enumerate(objectives, 1):
        print(f"  {i}. {obj.description}")
        print(f"     Level: {obj.level} | Domain: {obj.domain}")
        print(f"     Assessment: {obj.assessment_method}")
        print()
    
    return objectives


def example_research_analysis():
    """Example of research analysis"""
    print("🔬 Example: Research Analysis")
    print("=" * 50)
    
    # Analyze research on machine learning
    research_result = RESEARCH_TOOLS["research_analyzer"]._run(
        topic="Machine Learning in Education",
        depth="comprehensive",
        focus_areas=["pedagogy", "assessment", "technology"]
    )
    
    print("✅ Research analysis completed")
    print("Key findings:")
    print(research_result[:500] + "..." if len(research_result) > 500 else research_result)
    print()
    
    return research_result


def example_industry_analysis():
    """Example of industry trend analysis"""
    print("🏭 Example: Industry Trend Analysis")
    print("=" * 50)
    
    # Analyze industry trends
    industry_result = RESEARCH_TOOLS["industry_trend_analyzer"]._run(
        field="Data Science",
        timeframe="2024-2025"
    )
    
    print("✅ Industry trend analysis completed")
    print("Key trends:")
    print(industry_result[:500] + "..." if len(industry_result) > 500 else industry_result)
    print()
    
    return industry_result


def example_content_synthesis():
    """Example of content synthesis"""
    print("🔬 Example: Content Synthesis")
    print("=" * 50)
    
    # Initialize synthesizer
    synthesizer = ContentSynthesizer()
    
    # Sample research data
    research_data = [
        {
            "topic": "Machine Learning",
            "analysis": "Machine learning is transforming education through personalized learning, automated assessment, and intelligent tutoring systems."
        },
        {
            "topic": "Data Visualization",
            "analysis": "Modern data visualization tools enable students to create interactive dashboards and communicate insights effectively."
        }
    ]
    
    # Synthesize learning module
    module = synthesizer.synthesize_learning_module(
        research_data=research_data,
        target_audience="Undergraduate Students",
        module_topic="Introduction to Machine Learning",
        duration_hours=2.0
    )
    
    print("✅ Content synthesis completed")
    print(f"Module Title: {module.title}")
    print(f"Duration: {module.duration_minutes} minutes")
    print(f"Learning Objectives: {len(module.learning_objectives)}")
    print(f"Activities: {len(module.activities)}")
    print(f"Assessments: {len(module.assessments)}")
    print()
    
    return module


def example_agent_collaboration():
    """Example of multi-agent collaboration"""
    print("🤝 Example: Multi-Agent Collaboration")
    print("=" * 50)
    
    try:
        # Initialize agents
        agents = CurriculumAgents()
        
        # Create a curriculum modernization crew
        crew = agents.create_curriculum_modernization_crew()
        
        # Sample input data
        input_data = {
            "curriculum": {
                "title": "Introduction to Data Science",
                "description": "Basic data science course",
                "target_audience": "Undergraduate Students"
            },
            "focus_areas": ["Technology Integration", "Industry Alignment"],
            "collaboration_type": "Curriculum Modernization"
        }
        
        print("✅ Starting agent collaboration...")
        print("This may take several minutes...")
        
        # Run the crew (commented out to avoid API costs in example)
        # result = crew.kickoff(inputs=input_data)
        
        print("✅ Agent collaboration would complete here")
        print("Result would include comprehensive curriculum recommendations")
        print()
        
        return "Collaboration completed (simulated)"
        
    except Exception as e:
        print(f"❌ Agent collaboration failed: {str(e)}")
        return None


def example_gap_analysis():
    """Example of curriculum gap analysis"""
    print("📊 Example: Curriculum Gap Analysis")
    print("=" * 50)
    
    # Sample curriculum data
    curriculum_data = {
        "title": "Introduction to Data Science",
        "modules": [
            {"title": "Basic Statistics", "topics": ["mean", "median", "mode"]},
            {"title": "Data Visualization", "topics": ["charts", "graphs"]}
        ]
    }
    
    # Sample industry requirements
    industry_requirements = """
    Data scientists need skills in:
    - Machine learning algorithms
    - Cloud computing platforms
    - Big data technologies
    - Programming languages (Python, R, SQL)
    - Statistical modeling
    - Data visualization tools
    - Communication and presentation skills
    """
    
    # Analyze gaps
    gap_result = RESEARCH_TOOLS["curriculum_gap_analyzer"]._run(
        curriculum_data=json.dumps(curriculum_data),
        industry_requirements=industry_requirements
    )
    
    print("✅ Gap analysis completed")
    print("Key gaps identified:")
    print(gap_result[:500] + "..." if len(gap_result) > 500 else gap_result)
    print()
    
    return gap_result


def main():
    """Run all examples"""
    print("🎓 Agentic AI Curriculum Designer - Example Usage")
    print("=" * 60)
    print()
    
    # Validate configuration
    try:
        Config.validate_config()
        print("✅ Configuration validated")
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("Please set your OPENAI_API_KEY in the environment variables")
        return
    
    print()
    
    # Run examples
    try:
        # Example 1: Curriculum Analysis
        objectives = example_curriculum_analysis()
        
        # Example 2: Research Analysis
        research_result = example_research_analysis()
        
        # Example 3: Industry Analysis
        industry_result = example_industry_analysis()
        
        # Example 4: Content Synthesis
        module = example_content_synthesis()
        
        # Example 5: Gap Analysis
        gap_result = example_gap_analysis()
        
        # Example 6: Agent Collaboration (simulated)
        collaboration_result = example_agent_collaboration()
        
        print("🎉 All examples completed successfully!")
        print()
        print("Next steps:")
        print("1. Set up your OpenAI API key")
        print("2. Run 'streamlit run main.py' to start the web application")
        print("3. Upload your curriculum documents and start analyzing!")
        
    except Exception as e:
        print(f"❌ Example failed: {str(e)}")
        print("Make sure you have set your OPENAI_API_KEY environment variable")


if __name__ == "__main__":
    main()



