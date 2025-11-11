"""
Content Synthesis Module using LangChain for research integration
"""
import os
import json
from typing import Dict, List, Any, Optional
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.schema import HumanMessage, SystemMessage
from dataclasses import dataclass


@dataclass
class LearningModule:
    """Represents a synthesized learning module"""
    title: str
    description: str
    learning_objectives: List[str]
    content_structure: Dict[str, Any]
    activities: List[Dict[str, Any]]
    assessments: List[Dict[str, Any]]
    resources: List[str]
    technology_integration: List[str]
    duration_minutes: int


@dataclass
class AssessmentStrategy:
    """Represents an assessment strategy"""
    type: str
    description: str
    criteria: List[str]
    rubrics: Dict[str, Any]
    technology_tools: List[str]
    feedback_methods: List[str]


class ContentSynthesizer:
    """Synthesizes research and content into structured educational materials"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4-turbo-preview",
            temperature=0.5,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def synthesize_learning_module(
        self, 
        research_data: List[Dict[str, Any]], 
        target_audience: str,
        module_topic: str,
        duration_hours: float = 2.0
    ) -> LearningModule:
        """Synthesize research data into a comprehensive learning module"""
        
        synthesis_prompt = PromptTemplate(
            input_variables=["research_data", "target_audience", "module_topic", "duration_hours"],
            template="""
            As an expert instructional designer, synthesize the following research data into a comprehensive learning module:
            
            Research Data: {research_data}
            Target Audience: {target_audience}
            Module Topic: {module_topic}
            Duration: {duration_hours} hours
            
            Create a detailed learning module that includes:
            
            1. LEARNING OBJECTIVES (3-5 SMART objectives)
            2. CONTENT STRUCTURE:
               - Introduction and context
               - Key concepts and theories
               - Practical applications
               - Case studies and examples
               - Summary and conclusions
            
            3. LEARNING ACTIVITIES:
               - Interactive exercises
               - Group discussions
               - Hands-on projects
               - Reflection activities
               - Technology-enhanced activities
            
            4. ASSESSMENT STRATEGIES:
               - Formative assessments
               - Summative assessments
               - Peer assessments
               - Self-assessments
               - Rubrics and criteria
            
            5. RESOURCES AND MATERIALS:
               - Required readings
               - Multimedia resources
               - Online tools and platforms
               - Reference materials
            
            6. TECHNOLOGY INTEGRATION:
               - Digital tools and platforms
               - Interactive simulations
               - Collaborative technologies
               - Assessment technologies
            
            Ensure the module is:
            - Age-appropriate for {target_audience}
            - Engaging and interactive
            - Aligned with modern educational standards
            - Industry-relevant and practical
            - Measurable and assessable
            - Technology-enhanced
            
            Format as structured JSON with clear sections and detailed descriptions.
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=synthesis_prompt)
        result = chain.run(
            research_data=json.dumps(research_data, indent=2),
            target_audience=target_audience,
            module_topic=module_topic,
            duration_hours=duration_hours
        )
        
        # Parse the result into a LearningModule object
        try:
            module_data = json.loads(result)
            return self._parse_learning_module(module_data, module_topic, duration_hours)
        except json.JSONDecodeError:
            return self._create_fallback_module(module_topic, target_audience, duration_hours)
    
    def synthesize_assessment_strategy(
        self,
        learning_objectives: List[str],
        content_type: str,
        target_audience: str
    ) -> AssessmentStrategy:
        """Synthesize assessment strategies based on learning objectives"""
        
        assessment_prompt = PromptTemplate(
            input_variables=["learning_objectives", "content_type", "target_audience"],
            template="""
            Design a comprehensive assessment strategy for the following:
            
            Learning Objectives: {learning_objectives}
            Content Type: {content_type}
            Target Audience: {target_audience}
            
            Create an assessment strategy that includes:
            
            1. ASSESSMENT TYPES:
               - Formative assessments (ongoing feedback)
               - Summative assessments (final evaluation)
               - Authentic assessments (real-world tasks)
               - Peer and self-assessments
            
            2. ASSESSMENT CRITERIA:
               - Knowledge and understanding
               - Application and analysis
               - Critical thinking
               - Communication skills
               - Practical skills
            
            3. RUBRICS AND SCORING:
               - Detailed rubrics for each assessment
               - Clear performance indicators
               - Scoring scales and criteria
               - Feedback mechanisms
            
            4. TECHNOLOGY TOOLS:
               - Digital assessment platforms
               - Automated grading tools
               - Peer review systems
               - Portfolio platforms
            
            5. FEEDBACK METHODS:
               - Immediate feedback mechanisms
               - Detailed written feedback
               - Peer feedback systems
               - Self-reflection tools
            
            Ensure assessments are:
            - Aligned with learning objectives
            - Fair and unbiased
            - Engaging and motivating
            - Technology-enhanced
            - Actionable for improvement
            
            Format as structured JSON with detailed rubrics and implementation guidance.
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=assessment_prompt)
        result = chain.run(
            learning_objectives=json.dumps(learning_objectives),
            content_type=content_type,
            target_audience=target_audience
        )
        
        try:
            assessment_data = json.loads(result)
            return self._parse_assessment_strategy(assessment_data)
        except json.JSONDecodeError:
            return self._create_fallback_assessment(learning_objectives)
    
    def synthesize_curriculum_enhancements(
        self,
        current_curriculum: Dict[str, Any],
        industry_trends: Dict[str, Any],
        research_insights: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Synthesize curriculum enhancements based on multiple data sources"""
        
        enhancement_prompt = PromptTemplate(
            input_variables=["current_curriculum", "industry_trends", "research_insights"],
            template="""
            Analyze and synthesize curriculum enhancements based on the following data:
            
            Current Curriculum: {current_curriculum}
            Industry Trends: {industry_trends}
            Research Insights: {research_insights}
            
            Provide comprehensive enhancement recommendations:
            
            1. CONTENT UPDATES:
               - New topics to add
               - Outdated content to remove/update
               - Emerging concepts to integrate
               - Industry-relevant case studies
            
            2. SKILL DEVELOPMENT:
               - Technical skills to emphasize
               - Soft skills to integrate
               - Digital literacy components
               - Industry-specific competencies
            
            3. PEDAGOGICAL IMPROVEMENTS:
               - Active learning strategies
               - Technology integration
               - Collaborative learning methods
               - Personalized learning approaches
            
            4. ASSESSMENT ENHANCEMENTS:
               - Authentic assessment methods
               - Technology-enhanced assessments
               - Peer and self-assessment
               - Portfolio-based evaluation
            
            5. TECHNOLOGY INTEGRATION:
               - Digital tools and platforms
               - Virtual and augmented reality
               - AI and machine learning tools
               - Collaborative technologies
            
            6. INDUSTRY CONNECTIONS:
               - Guest speakers and experts
               - Industry partnerships
               - Internship opportunities
               - Real-world projects
            
            7. IMPLEMENTATION ROADMAP:
               - Priority levels for changes
               - Resource requirements
               - Timeline for implementation
               - Success metrics
            
            Format as structured JSON with actionable recommendations and implementation guidance.
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=enhancement_prompt)
        result = chain.run(
            current_curriculum=json.dumps(current_curriculum, indent=2),
            industry_trends=json.dumps(industry_trends, indent=2),
            research_insights=json.dumps(research_insights, indent=2)
        )
        
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"error": "Failed to parse enhancement recommendations", "raw_result": result}
    
    def _parse_learning_module(self, module_data: Dict[str, Any], topic: str, duration_hours: float) -> LearningModule:
        """Parse module data into LearningModule object"""
        
        return LearningModule(
            title=module_data.get("title", topic),
            description=module_data.get("description", ""),
            learning_objectives=module_data.get("learning_objectives", []),
            content_structure=module_data.get("content_structure", {}),
            activities=module_data.get("activities", []),
            assessments=module_data.get("assessments", []),
            resources=module_data.get("resources", []),
            technology_integration=module_data.get("technology_integration", []),
            duration_minutes=int(duration_hours * 60)
        )
    
    def _parse_assessment_strategy(self, assessment_data: Dict[str, Any]) -> AssessmentStrategy:
        """Parse assessment data into AssessmentStrategy object"""
        
        return AssessmentStrategy(
            type=assessment_data.get("type", "comprehensive"),
            description=assessment_data.get("description", ""),
            criteria=assessment_data.get("criteria", []),
            rubrics=assessment_data.get("rubrics", {}),
            technology_tools=assessment_data.get("technology_tools", []),
            feedback_methods=assessment_data.get("feedback_methods", [])
        )
    
    def _create_fallback_module(self, topic: str, audience: str, duration_hours: float) -> LearningModule:
        """Create a fallback module if parsing fails"""
        
        return LearningModule(
            title=f"Module: {topic}",
            description=f"Learning module on {topic} for {audience}",
            learning_objectives=[
                f"Understand key concepts in {topic}",
                f"Apply {topic} knowledge in practical contexts",
                f"Analyze {topic} applications in industry"
            ],
            content_structure={
                "introduction": f"Introduction to {topic}",
                "key_concepts": f"Core concepts in {topic}",
                "applications": f"Practical applications of {topic}",
                "summary": f"Summary and next steps"
            },
            activities=[
                {"type": "discussion", "description": f"Group discussion on {topic}"},
                {"type": "exercise", "description": f"Hands-on exercise with {topic}"}
            ],
            assessments=[
                {"type": "quiz", "description": f"Knowledge check on {topic}"},
                {"type": "project", "description": f"Practical project in {topic}"}
            ],
            resources=[f"Textbook chapter on {topic}", f"Online resources for {topic}"],
            technology_integration=["Learning management system", "Interactive simulations"],
            duration_minutes=int(duration_hours * 60)
        )
    
    def _create_fallback_assessment(self, learning_objectives: List[str]) -> AssessmentStrategy:
        """Create a fallback assessment strategy if parsing fails"""
        
        return AssessmentStrategy(
            type="comprehensive",
            description="Comprehensive assessment strategy",
            criteria=["knowledge", "application", "analysis", "communication"],
            rubrics={
                "knowledge": {"excellent": "4", "good": "3", "satisfactory": "2", "needs_improvement": "1"},
                "application": {"excellent": "4", "good": "3", "satisfactory": "2", "needs_improvement": "1"}
            },
            technology_tools=["LMS", "Online quizzes", "Digital portfolios"],
            feedback_methods=["Written feedback", "Peer review", "Self-reflection"]
        )
    
    def export_synthesized_content(self, content: Any, output_path: str):
        """Export synthesized content to JSON file"""
        
        if isinstance(content, LearningModule):
            content_dict = {
                "title": content.title,
                "description": content.description,
                "learning_objectives": content.learning_objectives,
                "content_structure": content.content_structure,
                "activities": content.activities,
                "assessments": content.assessments,
                "resources": content.resources,
                "technology_integration": content.technology_integration,
                "duration_minutes": content.duration_minutes
            }
        elif isinstance(content, AssessmentStrategy):
            content_dict = {
                "type": content.type,
                "description": content.description,
                "criteria": content.criteria,
                "rubrics": content.rubrics,
                "technology_tools": content.technology_tools,
                "feedback_methods": content.feedback_methods
            }
        else:
            content_dict = content
        
        with open(output_path, 'w', encoding='utf-8') as file:
            json.dump(content_dict, file, indent=2, ensure_ascii=False)



