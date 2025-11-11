"""
Main Application for Agentic AI Curriculum Designer
"""
import os
import json
import streamlit as st
from typing import Dict, List, Any, Optional
from datetime import datetime
import pandas as pd

# Import our modules
from config import Config
from curriculum_analyzer import CurriculumAnalyzer, Curriculum
from content_synthesizer import ContentSynthesizer, LearningModule, AssessmentStrategy
from agents.curriculum_agents import CurriculumAgents
from tools.research_tools import RESEARCH_TOOLS


class CurriculumDesignerApp:
    """Main application class for the Agentic AI Curriculum Designer"""
    
    def __init__(self):
        # Validate configuration
        Config.validate_config()
        
        # Initialize components
        self.curriculum_analyzer = CurriculumAnalyzer()
        self.content_synthesizer = ContentSynthesizer()
        self.curriculum_agents = CurriculumAgents()
        
        # Initialize session state
        if 'curriculum_data' not in st.session_state:
            st.session_state.curriculum_data = None
        if 'analysis_results' not in st.session_state:
            st.session_state.analysis_results = None
        if 'synthesized_content' not in st.session_state:
            st.session_state.synthesized_content = None
    
    def run(self):
        """Run the Streamlit application"""
        st.set_page_config(
            page_title="Agentic AI Curriculum Designer",
            page_icon="🎓",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        # Handle navigation redirects before rendering sidebar widgets
        if st.session_state.get("go_to_analysis"):
            st.session_state["nav_section"] = "Analysis"
            st.session_state["nav_page"] = "Curriculum Analysis"
            del st.session_state["go_to_analysis"]
        
        st.title("🎓 Agentic AI Curriculum Designer")
        st.markdown("""
        **Transform your curriculum with AI-powered analysis and modernization**
        
        This intelligent system helps educators rapidly update and modernize academic curricula using 
        advanced AI agents, research analysis, and industry trend integration.
        """)
        
        # Sidebar navigation
        st.sidebar.title("Navigation")

        section = st.sidebar.radio(
            "Section",
            ["Getting Started", "Analysis", "Collaboration", "Results"],
            index=0,
            key="nav_section"
        )

        if st.session_state.get("nav_section") == "Getting Started":
            page = st.sidebar.radio("Page", ["Home"], index=0, key="nav_page")
        elif st.session_state.get("nav_section") == "Analysis":
            page = st.sidebar.radio("Page", ["Curriculum Analysis", "Content Synthesis"], index=0, key="nav_page")
        elif st.session_state.get("nav_section") == "Collaboration":
            page = st.sidebar.radio("Page", ["Multi-Agent Collaboration"], index=0, key="nav_page")
        else:
            page = st.sidebar.radio("Page", ["Results & Export"], index=0, key="nav_page")
        
        # Route to appropriate page
        if page == "Home":
            self.show_home_page()
        elif page == "Curriculum Analysis":
            self.show_analysis_page()
        elif page == "Content Synthesis":
            self.show_synthesis_page()
        elif page == "Multi-Agent Collaboration":
            self.show_collaboration_page()
        elif page == "Results & Export":
            self.show_results_page()
    
    def show_home_page(self):
        """Display the home page with overview and quick start"""
        st.header("Welcome to the Agentic AI Curriculum Designer")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🚀 Quick Start")
            st.markdown("""
            1. **Upload Curriculum**: Upload your existing curriculum documents
            2. **Analyze Content**: Let AI analyze your materials and objectives
            3. **Synthesize Research**: Integrate latest research and trends
            4. **Collaborate with Agents**: Use specialized AI agents for enhancement
            5. **Export Results**: Get your modernized curriculum ready for implementation
            """)
            
            if st.button("Start New Analysis", type="primary"):
                st.session_state["go_to_analysis"] = True
                st.rerun()
        
        with col2:
            st.subheader("🤖 AI Agents")
            st.markdown("""
            - **Subject Matter Expert**: Deep domain expertise and content accuracy
            - **Instructional Designer**: Learning experience and pedagogy optimization
            - **Industry Trend Analyst**: Market alignment and skill gap analysis
            - **Curriculum Coordinator**: Holistic integration and project management
            """)
        
        st.subheader("📊 Features")
        features_col1, features_col2, features_col3 = st.columns(3)
        
        with features_col1:
            st.markdown("""
            **🔍 Research Analysis**
            - Academic paper analysis
            - Trend identification
            - Content gap analysis
            """)
        
        with features_col2:
            st.markdown("""
            **🎯 Content Synthesis**
            - Learning module creation
            - Assessment strategy design
            - Technology integration
            """)
        
        with features_col3:
            st.markdown("""
            **🤝 Multi-Agent Collaboration**
            - Specialized AI agents
            - Coordinated workflows
            - Comprehensive recommendations
            """)
    
    def show_analysis_page(self):
        """Display the curriculum analysis page"""
        st.header("📚 Curriculum Analysis")
        # Quick search removed to avoid connection issues; use analysis workflow below

        # File upload section
        st.subheader("Upload Curriculum Materials")
        uploaded_files = st.file_uploader(
            "Upload curriculum documents (PDF, DOCX, TXT)",
            type=['pdf', 'docx', 'txt'],
            accept_multiple_files=True,
            help="Upload your existing curriculum documents for analysis"
        )
        
        if uploaded_files:
            st.success(f"Uploaded {len(uploaded_files)} file(s)")
            
            # Manual input section
            st.subheader("Or Enter Curriculum Information Manually")
            
            col1, col2 = st.columns(2)
            
            with col1:
                course_title = st.text_input("Course Title", placeholder="e.g., Introduction to Data Science")
                target_audience = st.selectbox(
                    "Target Audience",
                    ["Undergraduate Students", "Graduate Students", "Professional Development", "K-12 Students"]
                )
                duration_weeks = st.number_input("Duration (weeks)", min_value=1, max_value=52, value=12)
            
            with col2:
                course_description = st.text_area("Course Description", height=100)
                prerequisites = st.text_area("Prerequisites", height=100)
            
            # Learning objectives input
            st.subheader("Learning Objectives")
            objectives_text = st.text_area(
                "Enter learning objectives (one per line)",
                height=150,
                placeholder="Students will be able to analyze data using statistical methods\nStudents will be able to create data visualizations\nStudents will be able to interpret results and draw conclusions"
            )
            
            # Analysis options
            st.subheader("Analysis Options")
            col1, col2 = st.columns(2)
            
            with col1:
                analysis_depth = st.selectbox(
                    "Analysis Depth",
                    ["Basic", "Comprehensive", "Deep"],
                    help="Choose the depth of analysis for your curriculum"
                )
                
                include_industry_analysis = st.checkbox(
                    "Include Industry Trend Analysis",
                    value=True,
                    help="Analyze industry trends and job market demands"
                )
            
            with col2:
                focus_areas = st.multiselect(
                    "Focus Areas",
                    ["Technology Integration", "Assessment Methods", "Practical Applications", "Industry Alignment", "Student Engagement"],
                    default=["Technology Integration", "Industry Alignment"]
                )
            
            # Run analysis button
            if st.button("🔍 Analyze Curriculum", type="primary"):
                with st.spinner("Analyzing curriculum... This may take a few minutes."):
                    try:
                        # Create curriculum data structure
                        curriculum_data = {
                            "title": course_title,
                            "description": course_description,
                            "target_audience": target_audience,
                            "duration_weeks": duration_weeks,
                            "prerequisites": prerequisites,
                            "objectives_text": objectives_text
                        }
                        
                        # Analyze learning objectives
                        if objectives_text:
                            objectives = self.curriculum_analyzer.analyze_learning_objectives(objectives_text)
                            curriculum_data["objectives"] = objectives
                        
                        # Store in session state
                        st.session_state.curriculum_data = curriculum_data
                        
                        # Run industry analysis if requested
                        if include_industry_analysis and course_title:
                            industry_analysis = RESEARCH_TOOLS["industry_trend_analyzer"]._run(
                                field=course_title,
                                timeframe="2024-2025"
                            )
                            curriculum_data["industry_analysis"] = industry_analysis
                        
                        st.success("✅ Curriculum analysis completed!")
                        st.session_state.analysis_results = curriculum_data
                        
                    except Exception as e:
                        st.error(f"❌ Analysis failed: {str(e)}")
        
        # Display analysis results if available
        if st.session_state.analysis_results:
            self.display_analysis_results()
    
    def show_synthesis_page(self):
        """Display the content synthesis page"""
        st.header("🔬 Content Synthesis")
        
        if not st.session_state.analysis_results:
            st.warning("⚠️ Please complete curriculum analysis first.")
            return
        
        st.subheader("Research Integration")
        
        # Research data input
        research_topics = st.multiselect(
            "Select Research Topics",
            ["Machine Learning", "Artificial Intelligence", "Data Analytics", "Cloud Computing", "Cybersecurity", "Software Engineering"],
            help="Select relevant research areas for your curriculum"
        )
        
        if research_topics:
            col1, col2 = st.columns(2)
            
            with col1:
                synthesis_depth = st.selectbox(
                    "Synthesis Depth",
                    ["Basic", "Comprehensive", "Advanced"],
                    help="Choose how deeply to integrate research"
                )
                
                content_type = st.selectbox(
                    "Content Type",
                    ["Learning Module", "Assessment Strategy", "Course Enhancement", "Full Curriculum"],
                    help="Select the type of content to synthesize"
                )
            
            with col2:
                target_options = ["Undergraduate Students", "Graduate Students", "Professional Development", "K-12 Students"]
                default_audience = st.session_state.analysis_results.get("target_audience", "Undergraduate Students")
                default_index = target_options.index(default_audience) if default_audience in target_options else 0
                target_audience = st.selectbox(
                    "Target Audience",
                    target_options,
                    index=default_index
                )
                
                duration_hours = st.number_input(
                    "Duration (hours)",
                    min_value=0.5,
                    max_value=40.0,
                    value=2.0,
                    step=0.5
                )
            
            # Synthesis options
            st.subheader("Synthesis Options")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                include_technology = st.checkbox("Include Technology Integration", value=True)
                include_assessments = st.checkbox("Include Assessment Strategies", value=True)
            
            with col2:
                include_activities = st.checkbox("Include Learning Activities", value=True)
                include_resources = st.checkbox("Include Resources", value=True)
            
            with col3:
                include_industry = st.checkbox("Include Industry Applications", value=True)
                include_collaboration = st.checkbox("Include Collaborative Elements", value=True)
            
            # Run synthesis
            if st.button("🔬 Synthesize Content", type="primary"):
                with st.spinner("Synthesizing content... This may take a few minutes."):
                    try:
                        # Prepare research data (LLM-backed)
                        research_data = []
                        for topic in research_topics:
                            research_result = RESEARCH_TOOLS["research_analyzer"]._run(
                                topic=topic,
                                depth=synthesis_depth.lower(),
                                focus_areas=[]
                            )
                            research_data.append({
                                "topic": topic,
                                "analysis": research_result
                            })

                        # Synthesize content based on type (LLM-backed)
                        if content_type == "Learning Module":
                            synthesized = self.content_synthesizer.synthesize_learning_module(
                                research_data=research_data,
                                target_audience=target_audience,
                                module_topic=st.session_state.analysis_results.get("title", "Curriculum Topic"),
                                duration_hours=duration_hours
                            )
                        elif content_type == "Assessment Strategy":
                            objectives = [obj.description for obj in st.session_state.analysis_results.get("objectives", [])]
                            synthesized = self.content_synthesizer.synthesize_assessment_strategy(
                                learning_objectives=objectives,
                                content_type=content_type,
                                target_audience=target_audience
                            )
                        else:
                            synthesized = self.content_synthesizer.synthesize_curriculum_enhancements(
                                current_curriculum=st.session_state.analysis_results,
                                industry_trends=st.session_state.analysis_results.get("industry_analysis", {}),
                                research_insights={"research_data": research_data}
                            )

                        st.session_state.synthesized_content = synthesized
                        st.success("✅ Content synthesis completed!")

                    except Exception as e:
                        # Offline/connection fallback: create basic synthesized content without API calls
                        fallback_topic = st.session_state.analysis_results.get("title", "Curriculum Topic")
                        if content_type == "Learning Module":
                            st.warning("⚠️ Connection issue detected. Using offline fallback synthesis.")
                            st.session_state.synthesized_content = {
                                "title": f"{fallback_topic} - Draft Module",
                                "description": f"Draft learning module for {fallback_topic} (offline mode).",
                                "duration_minutes": int(duration_hours * 60),
                                "learning_objectives": [
                                    "Understand core concepts",
                                    "Apply concepts in practical scenarios",
                                    "Evaluate outcomes against objectives"
                                ],
                                "activities": [
                                    {"type": "Lecture", "description": "Overview of key ideas"},
                                    {"type": "Hands-on", "description": "Guided practical exercise"},
                                    {"type": "Discussion", "description": "Reflect and share insights"}
                                ],
                                "assessments": [
                                    {"type": "Quiz", "description": "Short knowledge check"},
                                    {"type": "Project", "description": "Small applied assignment"}
                                ],
                                "notes": "Generated in offline fallback mode due to connection error."
                            }
                            st.success("✅ Offline draft module created.")
                        elif content_type == "Assessment Strategy":
                            st.warning("⚠️ Connection issue detected. Using offline fallback synthesis.")
                            objectives = [obj.description for obj in st.session_state.analysis_results.get("objectives", [])] or ["Define clear learning outcomes"]
                            st.session_state.synthesized_content = {
                                "type": "Assessment Strategy (Draft)",
                                "objectives": objectives,
                                "methods": [
                                    {"type": "Formative", "example": "Weekly quizzes"},
                                    {"type": "Summative", "example": "Capstone project with rubric"}
                                ],
                                "rubrics": [
                                    {"criterion": "Understanding", "levels": ["Beginning", "Developing", "Proficient", "Advanced"]},
                                    {"criterion": "Application", "levels": ["Beginning", "Developing", "Proficient", "Advanced"]}
                                ],
                                "notes": "Generated in offline fallback mode due to connection error."
                            }
                            st.success("✅ Offline draft assessment strategy created.")
                        else:
                            st.warning("⚠️ Connection issue detected. Using offline fallback synthesis.")
                            st.session_state.synthesized_content = {
                                "type": "Curriculum Enhancements (Draft)",
                                "recommendations": [
                                    "Integrate recent industry case studies",
                                    "Add practical labs aligned to objectives",
                                    "Introduce iterative assessment checkpoints"
                                ],
                                "implementation": [
                                    "Phase updates over 2-3 iterations",
                                    "Pilot with small cohort and gather feedback",
                                    "Refine materials based on outcomes"
                                ],
                                "notes": "Generated in offline fallback mode due to connection error."
                            }
                            st.success("✅ Offline draft recommendations created.")
        
        # Display synthesized content
        if st.session_state.synthesized_content:
            self.display_synthesized_content()
    
    def show_collaboration_page(self):
        """Display the multi-agent collaboration page"""
        st.header("🤝 Multi-Agent Collaboration")
        
        if not st.session_state.analysis_results:
            st.warning("⚠️ Please complete curriculum analysis first.")
            return
        
        st.subheader("AI Agent Collaboration")
        st.markdown("""
        Our specialized AI agents will collaborate to provide comprehensive curriculum enhancement recommendations.
        Each agent brings unique expertise to the curriculum development process.
        """)
        
        # Agent selection
        st.subheader("Select Agents for Collaboration")
        
        col1, col2 = st.columns(2)
        
        with col1:
            use_sme = st.checkbox("Subject Matter Expert", value=True, help="Deep domain expertise and content accuracy")
            use_id = st.checkbox("Instructional Designer", value=True, help="Learning experience optimization")
        
        with col2:
            use_ita = st.checkbox("Industry Trend Analyst", value=True, help="Market alignment and skill gaps")
            use_cc = st.checkbox("Curriculum Coordinator", value=True, help="Holistic integration and management")
        
        # Collaboration options
        st.subheader("Collaboration Options")
        
        col1, col2 = st.columns(2)
        
        with col1:
            collaboration_type = st.selectbox(
                "Collaboration Type",
                ["Curriculum Modernization", "Content Development", "Assessment Enhancement", "Full Curriculum Redesign"],
                help="Select the type of collaboration workflow"
            )
            
            max_iterations = st.slider(
                "Maximum Iterations",
                min_value=1,
                max_value=10,
                value=3,
                help="Maximum number of agent collaboration rounds"
            )
        
        with col2:
            focus_areas = st.multiselect(
                "Focus Areas",
                ["Technology Integration", "Industry Alignment", "Student Engagement", "Assessment Methods", "Practical Applications"],
                default=["Technology Integration", "Industry Alignment"]
            )
            
            output_format = st.selectbox(
                "Output Format",
                ["Detailed Report", "Implementation Plan", "Summary Recommendations", "Full Documentation"]
            )
        
        # Run collaboration
        if st.button("🤝 Start Agent Collaboration", type="primary"):
            with st.spinner("Agents are collaborating... This may take several minutes."):
                try:
                    # Create appropriate crew based on collaboration type
                    if collaboration_type == "Curriculum Modernization":
                        crew = self.curriculum_agents.create_curriculum_modernization_crew()
                    else:
                        crew = self.curriculum_agents.create_content_development_crew()
                    
                    # Prepare input data
                    input_data = {
                        "curriculum": st.session_state.analysis_results,
                        "focus_areas": focus_areas,
                        "collaboration_type": collaboration_type
                    }
                    
                    # Run the crew
                    result = crew.kickoff(inputs=input_data)
                    
                    # Store results
                    st.session_state.collaboration_results = {
                        "type": collaboration_type,
                        "result": result,
                        "timestamp": datetime.now().isoformat(),
                        "agents_used": [use_sme, use_id, use_ita, use_cc]
                    }
                    
                    st.success("✅ Agent collaboration completed!")
                    
                except Exception as e:
                    # Offline fallback result
                    st.warning("⚠️ Collaboration connection issue detected. Creating offline draft recommendations.")
                    fallback = {
                        "summary": f"Offline draft for {collaboration_type}",
                        "focus_areas": focus_areas,
                        "recommendations": [
                            "Align modules to clear, measurable objectives",
                            "Introduce practical, industry-aligned activities",
                            "Add iterative assessments with rubrics",
                            "Plan phased rollout and collect feedback"
                        ],
                        "notes": "Generated in offline fallback mode due to connection error."
                    }
                    st.session_state.collaboration_results = {
                        "type": collaboration_type,
                        "result": fallback,
                        "timestamp": datetime.now().isoformat(),
                        "agents_used": [use_sme, use_id, use_ita, use_cc]
                    }
                    st.success("✅ Offline draft collaboration results created.")
        
        # Display collaboration results
        if 'collaboration_results' in st.session_state:
            self.display_collaboration_results()
    
    def show_results_page(self):
        """Display results and export options"""
        st.header("📊 Results & Export")
        
        # Results summary
        if st.session_state.analysis_results or st.session_state.synthesized_content:
            st.subheader("Analysis Summary")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Curriculum Analyzed", "✅" if st.session_state.analysis_results else "❌")
            
            with col2:
                st.metric("Content Synthesized", "✅" if st.session_state.synthesized_content else "❌")
            
            with col3:
                st.metric("Agent Collaboration", "✅" if 'collaboration_results' in st.session_state else "❌")
        
        # Export options
        st.subheader("Export Options")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("📄 Export Analysis Report", type="primary"):
                self.export_analysis_report()
            
            if st.button("📚 Export Curriculum", type="primary"):
                self.export_curriculum()
        
        with col2:
            if st.button("🔬 Export Synthesized Content", type="primary"):
                self.export_synthesized_content()
            
            if st.button("🤝 Export Collaboration Results", type="primary"):
                self.export_collaboration_results()
        
        # Display all results
        if st.session_state.analysis_results:
            with st.expander("📊 Analysis Results", expanded=False):
                st.json(st.session_state.analysis_results)
        
        if st.session_state.synthesized_content:
            with st.expander("🔬 Synthesized Content", expanded=False):
                if hasattr(st.session_state.synthesized_content, '__dict__'):
                    st.json(st.session_state.synthesized_content.__dict__)
                else:
                    st.json(st.session_state.synthesized_content)
        
        if 'collaboration_results' in st.session_state:
            with st.expander("🤝 Collaboration Results", expanded=False):
                st.json(st.session_state.collaboration_results)
    
    def display_analysis_results(self):
        """Display curriculum analysis results"""
        st.subheader("📊 Analysis Results")
        
        results = st.session_state.analysis_results
        
        # Basic information
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"**Course Title:** {results.get('title', 'N/A')}")
            st.markdown(f"**Target Audience:** {results.get('target_audience', 'N/A')}")
            st.markdown(f"**Duration:** {results.get('duration_weeks', 'N/A')} weeks")
        
        with col2:
            st.markdown(f"**Description:** {results.get('description', 'N/A')}")
            st.markdown(f"**Prerequisites:** {results.get('prerequisites', 'N/A')}")
        
        # Learning objectives
        if 'objectives' in results and results['objectives']:
            st.subheader("🎯 Learning Objectives")
            for i, obj in enumerate(results['objectives'], 1):
                st.markdown(f"**{i}.** {obj.description}")
                st.markdown(f"   - Level: {obj.level} | Domain: {obj.domain}")
        
        # Industry analysis
        if 'industry_analysis' in results:
            st.subheader("🏭 Industry Analysis")
            st.text_area("Industry Trends", results['industry_analysis'], height=200, disabled=True)
    
    def display_synthesized_content(self):
        """Display synthesized content results"""
        st.subheader("🔬 Synthesized Content")
        
        content = st.session_state.synthesized_content
        
        if hasattr(content, 'title'):
            # LearningModule object
            st.markdown(f"**Title:** {content.title}")
            st.markdown(f"**Description:** {content.description}")
            st.markdown(f"**Duration:** {content.duration_minutes} minutes")
            
            if content.learning_objectives:
                st.subheader("🎯 Learning Objectives")
                for i, obj in enumerate(content.learning_objectives, 1):
                    st.markdown(f"**{i}.** {obj}")
            
            if content.activities:
                st.subheader("🎮 Learning Activities")
                for activity in content.activities:
                    st.markdown(f"**{activity.get('type', 'Activity')}:** {activity.get('description', '')}")
            
            if content.assessments:
                st.subheader("📝 Assessments")
                for assessment in content.assessments:
                    st.markdown(f"**{assessment.get('type', 'Assessment')}:** {assessment.get('description', '')}")
        
        else:
            # Dictionary or other format
            st.json(content)
    
    def display_collaboration_results(self):
        """Display agent collaboration results"""
        st.subheader("🤝 Agent Collaboration Results")
        
        results = st.session_state.collaboration_results
        
        st.markdown(f"**Collaboration Type:** {results['type']}")
        st.markdown(f"**Completed:** {results['timestamp']}")
        
        # Display the main result
        if hasattr(results['result'], 'raw'):
            st.text_area("Collaboration Output", results['result'].raw, height=300, disabled=True)
        else:
            st.text_area("Collaboration Output", str(results['result']), height=300, disabled=True)
    
    def export_analysis_report(self):
        """Export analysis report"""
        if st.session_state.analysis_results:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"curriculum_analysis_{timestamp}.json"
            
            with open(f"output/{filename}", 'w', encoding='utf-8') as f:
                json.dump(st.session_state.analysis_results, f, indent=2, ensure_ascii=False, default=str)
            
            st.success(f"✅ Analysis report exported to output/{filename}")
        else:
            st.warning("⚠️ No analysis results to export")
    
    def export_curriculum(self):
        """Export curriculum data"""
        if st.session_state.analysis_results:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"curriculum_{timestamp}.json"
            
            with open(f"output/{filename}", 'w', encoding='utf-8') as f:
                json.dump(st.session_state.analysis_results, f, indent=2, ensure_ascii=False, default=str)
            
            st.success(f"✅ Curriculum exported to output/{filename}")
        else:
            st.warning("⚠️ No curriculum data to export")
    
    def export_synthesized_content(self):
        """Export synthesized content"""
        if st.session_state.synthesized_content:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"synthesized_content_{timestamp}.json"
            
            if hasattr(st.session_state.synthesized_content, '__dict__'):
                content_dict = st.session_state.synthesized_content.__dict__
            else:
                content_dict = st.session_state.synthesized_content
            
            with open(f"output/{filename}", 'w', encoding='utf-8') as f:
                json.dump(content_dict, f, indent=2, ensure_ascii=False, default=str)
            
            st.success(f"✅ Synthesized content exported to output/{filename}")
        else:
            st.warning("⚠️ No synthesized content to export")
    
    def export_collaboration_results(self):
        """Export collaboration results"""
        if 'collaboration_results' in st.session_state:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"collaboration_results_{timestamp}.json"
            
            with open(f"output/{filename}", 'w', encoding='utf-8') as f:
                json.dump(st.session_state.collaboration_results, f, indent=2, ensure_ascii=False, default=str)
            
            st.success(f"✅ Collaboration results exported to output/{filename}")
        else:
            st.warning("⚠️ No collaboration results to export")


def main():
    """Main function to run the application"""
    app = CurriculumDesignerApp()
    app.run()


if __name__ == "__main__":
    main()



