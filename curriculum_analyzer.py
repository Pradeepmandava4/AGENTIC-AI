"""
Curriculum Analysis Module for processing existing materials and objectives
"""
import os
import json
import pandas as pd
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import re


@dataclass
class LearningObjective:
    """Represents a learning objective"""
    id: str
    description: str
    level: str  # Bloom's taxonomy level
    domain: str  # cognitive, affective, psychomotor
    assessment_method: str
    prerequisites: List[str]


@dataclass
class CourseModule:
    """Represents a course module"""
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
    """Represents a complete curriculum"""
    title: str
    description: str
    target_audience: str
    duration_weeks: int
    modules: List[CourseModule]
    overall_objectives: List[LearningObjective]
    prerequisites: List[str]
    assessment_strategy: str


class CurriculumAnalyzer:
    """Analyzes existing curriculum materials and extracts structured information"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model="gpt-4-turbo-preview",
            temperature=0.3,
            api_key=os.getenv("OPENAI_API_KEY")
        )
    
    def analyze_curriculum_document(self, document_path: str) -> Curriculum:
        """Analyze a curriculum document and extract structured information"""
        
        # Read document content
        with open(document_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Extract curriculum information using LLM
        curriculum_data = self._extract_curriculum_structure(content)
        
        # Parse and structure the data
        curriculum = self._parse_curriculum_data(curriculum_data)
        
        return curriculum
    
    def analyze_learning_objectives(self, objectives_text: str) -> List[LearningObjective]:
        """Analyze and structure learning objectives"""
        
        analysis_prompt = PromptTemplate(
            input_variables=["objectives_text"],
            template="""
            Analyze the following learning objectives and extract structured information:
            
            {objectives_text}
            
            For each objective, provide:
            1. A unique ID
            2. The objective description
            3. Bloom's taxonomy level (remember, understand, apply, analyze, evaluate, create)
            4. Learning domain (cognitive, affective, psychomotor)
            5. Suggested assessment method
            6. Prerequisites (if any)
            
            Format as JSON array with the following structure:
            [
                {{
                    "id": "obj_1",
                    "description": "objective text",
                    "level": "apply",
                    "domain": "cognitive",
                    "assessment_method": "project",
                    "prerequisites": ["prereq1", "prereq2"]
                }}
            ]
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=analysis_prompt)
        result = chain.run(objectives_text=objectives_text)
        
        # Parse JSON result
        try:
            objectives_data = json.loads(result)
            objectives = []
            for obj_data in objectives_data:
                objective = LearningObjective(
                    id=obj_data["id"],
                    description=obj_data["description"],
                    level=obj_data["level"],
                    domain=obj_data["domain"],
                    assessment_method=obj_data["assessment_method"],
                    prerequisites=obj_data.get("prerequisites", [])
                )
                objectives.append(objective)
            return objectives
        except json.JSONDecodeError:
            # Fallback parsing if JSON is malformed
            return self._fallback_parse_objectives(result)
    
    def analyze_course_content(self, content_text: str) -> Dict[str, Any]:
        """Analyze course content and extract key information"""
        
        content_prompt = PromptTemplate(
            input_variables=["content_text"],
            template="""
            Analyze the following course content and extract:
            
            {content_text}
            
            1. Main topics and subtopics
            2. Key concepts and theories
            3. Practical applications
            4. Required skills and competencies
            5. Technology requirements
            6. Assessment opportunities
            7. Learning activities
            8. Resource needs
            
            Format as structured JSON with clear categories.
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=content_prompt)
        result = chain.run(content_text=content_text)
        
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"error": "Failed to parse content analysis", "raw_result": result}
    
    def identify_curriculum_gaps(self, curriculum: Curriculum, industry_requirements: str) -> Dict[str, Any]:
        """Identify gaps between curriculum and industry requirements"""
        
        gap_prompt = PromptTemplate(
            input_variables=["curriculum", "industry_requirements"],
            template="""
            Analyze the following curriculum against industry requirements to identify gaps:
            
            Curriculum: {curriculum}
            Industry Requirements: {industry_requirements}
            
            Identify:
            1. Missing skills and competencies
            2. Outdated content areas
            3. Technology gaps
            4. Assessment improvements needed
            5. Practical application opportunities
            6. Industry alignment issues
            7. Priority areas for updates
            
            Provide specific recommendations with priority levels (high, medium, low).
            Format as structured JSON.
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=gap_prompt)
        result = chain.run(
            curriculum=json.dumps(curriculum.__dict__, default=str, indent=2),
            industry_requirements=industry_requirements
        )
        
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"error": "Failed to parse gap analysis", "raw_result": result}
    
    def _extract_curriculum_structure(self, content: str) -> str:
        """Extract curriculum structure using LLM"""
        
        structure_prompt = PromptTemplate(
            input_variables=["content"],
            template="""
            Extract the curriculum structure from the following content:
            
            {content}
            
            Identify and extract:
            1. Course title and description
            2. Target audience
            3. Duration and schedule
            4. Learning objectives
            5. Course modules/units
            6. Assessment methods
            7. Prerequisites
            8. Resources and materials
            
            Format as structured JSON with clear hierarchy.
            """
        )
        
        chain = LLMChain(llm=self.llm, prompt=structure_prompt)
        return chain.run(content=content)
    
    def _parse_curriculum_data(self, curriculum_data: str) -> Curriculum:
        """Parse extracted curriculum data into structured objects"""
        
        try:
            data = json.loads(curriculum_data)
            
            # Parse learning objectives
            objectives = []
            for obj_data in data.get("learning_objectives", []):
                objective = LearningObjective(
                    id=obj_data.get("id", ""),
                    description=obj_data.get("description", ""),
                    level=obj_data.get("level", "understand"),
                    domain=obj_data.get("domain", "cognitive"),
                    assessment_method=obj_data.get("assessment_method", ""),
                    prerequisites=obj_data.get("prerequisites", [])
                )
                objectives.append(objective)
            
            # Parse modules
            modules = []
            for module_data in data.get("modules", []):
                module_objectives = []
                for obj_data in module_data.get("learning_objectives", []):
                    objective = LearningObjective(
                        id=obj_data.get("id", ""),
                        description=obj_data.get("description", ""),
                        level=obj_data.get("level", "understand"),
                        domain=obj_data.get("domain", "cognitive"),
                        assessment_method=obj_data.get("assessment_method", ""),
                        prerequisites=obj_data.get("prerequisites", [])
                    )
                    module_objectives.append(objective)
                
                module = CourseModule(
                    id=module_data.get("id", ""),
                    title=module_data.get("title", ""),
                    description=module_data.get("description", ""),
                    learning_objectives=module_objectives,
                    content_topics=module_data.get("content_topics", []),
                    duration_hours=module_data.get("duration_hours", 0),
                    assessment_methods=module_data.get("assessment_methods", []),
                    resources=module_data.get("resources", [])
                )
                modules.append(module)
            
            # Create curriculum object
            curriculum = Curriculum(
                title=data.get("title", ""),
                description=data.get("description", ""),
                target_audience=data.get("target_audience", ""),
                duration_weeks=data.get("duration_weeks", 0),
                modules=modules,
                overall_objectives=objectives,
                prerequisites=data.get("prerequisites", []),
                assessment_strategy=data.get("assessment_strategy", "")
            )
            
            return curriculum
            
        except json.JSONDecodeError:
            # Create a basic curriculum structure if parsing fails
            return self._create_fallback_curriculum(curriculum_data)
    
    def _fallback_parse_objectives(self, objectives_text: str) -> List[LearningObjective]:
        """Fallback method to parse objectives if JSON parsing fails"""
        objectives = []
        lines = objectives_text.split('\n')
        
        for i, line in enumerate(lines):
            if line.strip() and not line.startswith('{') and not line.startswith('['):
                objective = LearningObjective(
                    id=f"obj_{i+1}",
                    description=line.strip(),
                    level="understand",
                    domain="cognitive",
                    assessment_method="assessment",
                    prerequisites=[]
                )
                objectives.append(objective)
        
        return objectives
    
    def _create_fallback_curriculum(self, content: str) -> Curriculum:
        """Create a basic curriculum structure if parsing fails"""
        return Curriculum(
            title="Extracted Curriculum",
            description="Curriculum extracted from document",
            target_audience="Students",
            duration_weeks=12,
            modules=[],
            overall_objectives=[],
            prerequisites=[],
            assessment_strategy="Various assessment methods"
        )
    
    def export_curriculum_analysis(self, curriculum: Curriculum, output_path: str):
        """Export curriculum analysis to JSON file"""
        
        curriculum_dict = {
            "title": curriculum.title,
            "description": curriculum.description,
            "target_audience": curriculum.target_audience,
            "duration_weeks": curriculum.duration_weeks,
            "prerequisites": curriculum.prerequisites,
            "assessment_strategy": curriculum.assessment_strategy,
            "overall_objectives": [
                {
                    "id": obj.id,
                    "description": obj.description,
                    "level": obj.level,
                    "domain": obj.domain,
                    "assessment_method": obj.assessment_method,
                    "prerequisites": obj.prerequisites
                }
                for obj in curriculum.overall_objectives
            ],
            "modules": [
                {
                    "id": module.id,
                    "title": module.title,
                    "description": module.description,
                    "duration_hours": module.duration_hours,
                    "content_topics": module.content_topics,
                    "assessment_methods": module.assessment_methods,
                    "resources": module.resources,
                    "learning_objectives": [
                        {
                            "id": obj.id,
                            "description": obj.description,
                            "level": obj.level,
                            "domain": obj.domain,
                            "assessment_method": obj.assessment_method,
                            "prerequisites": obj.prerequisites
                        }
                        for obj in module.learning_objectives
                    ]
                }
                for module in curriculum.modules
            ]
        }
        
        with open(output_path, 'w', encoding='utf-8') as file:
            json.dump(curriculum_dict, file, indent=2, ensure_ascii=False)
