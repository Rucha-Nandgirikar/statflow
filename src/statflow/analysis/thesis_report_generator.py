"""
Thesis-Quality Report Generator
Generates professional academic reports at Master's thesis standard
"""

from typing import Dict, Any
import json
from openai import OpenAI

from .thesis_quality_prompts import (
    get_thesis_system_prompt,
    get_main_study_time_prompt,
    get_main_study_accuracy_prompt,
    get_main_study_satisfaction_prompt,
    get_expert_novice_prompt,
    get_overall_summary_prompt
)


class ThesisReportGenerator:
    """Generates thesis-quality academic reports."""
    
    def __init__(self, config: Dict):
        """Initialize with OpenAI configuration."""
        self.config = config
        self.openai_config = config.get('openai', {})
        self.api_key = self.openai_config.get('api_key', '')
        self.model = self.openai_config.get('model', 'gpt-4o-mini')
        self.enabled = self.openai_config.get('enabled', False)
        
        print("="*80)
        print("  THESIS-QUALITY REPORT GENERATOR")
        print("="*80)
        print(f"[*] Model: {self.model}")
        print(f"[*] OpenAI Enabled: {self.enabled}")
        print(f"[*] API Key Present: {'Yes' if self.api_key else 'No'}")
        
        if self.enabled and self.api_key:
            self.client = OpenAI(api_key=self.api_key)
            print("[+] SUCCESS: Ready to generate thesis-quality reports!")
        else:
            self.client = None
            print("[!] WARNING: OpenAI not enabled. Set 'enabled': true in config.json")
        
        print("="*80)
        print()
    
    def generate_thesis_section(self, 
                                section_type: str,
                                data: Dict,
                                context: Dict) -> str:
        """
        Generate a single thesis-quality section.
        
        Args:
            section_type: Type of section (participant, expert_novice, graph_type, summary)
            data: Section-specific data
            context: Experiment context
        
        Returns:
            Comprehensive thesis-quality analysis (1200-2000 words)
        """
        if not self.client:
            return f"⚠️ OpenAI not configured. Section: {section_type}\n\nEnable OpenAI in config.json for thesis-quality analysis."
        
        # Get appropriate prompt
        if section_type == 'time_analysis':
            user_prompt = get_main_study_time_prompt(data, context)
            section_name = "Main Study: Time-on-Task"
        elif section_type == 'accuracy_analysis':
            user_prompt = get_main_study_accuracy_prompt(data, context)
            section_name = "Main Study: Accuracy"
        elif section_type == 'satisfaction_analysis':
            user_prompt = get_main_study_satisfaction_prompt(data, context)
            section_name = "Main Study: User Satisfaction"
        elif section_type == 'expert_novice':
            user_prompt = get_expert_novice_prompt(data, context)
            section_name = "Expert vs Novice Analysis"
        elif section_type == 'overall_summary':
            user_prompt = get_overall_summary_prompt(data, context)
            section_name = "Overall Summary and Key Findings"
        else:
            return f"Unknown section type: {section_type}"
        
        print(f"[*] Generating Section {section_name}")
        print(f"[*] Expected length: 600-1200 words (concise, focused)")
        print(f"[*] This will take 20-40 seconds...")
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": get_thesis_system_prompt()},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=5000  # Allow for longer responses
            )
            
            content = response.choices[0].message.content
            word_count = len(content.split())
            
            print(f"[+] Section complete: {word_count} words generated")
            
            if word_count < 500:
                print(f"[!] WARNING: Section is shorter than expected")
            elif word_count >= 600:
                print(f"[+] EXCELLENT: Target length achieved!")
            
            return content
            
        except Exception as e:
            print(f"[!] ERROR generating section: {e}")
            return f"Error: {str(e)}"
    
    def generate_complete_thesis_report(self, 
                                        excel_data: Dict,
                                        context: Dict) -> Dict[str, str]:
        """
        Generate complete thesis-quality report with all sections.
        
        Args:
            excel_data: All data extracted from Excel
            context: Experiment context
        
        Returns:
            Dictionary with each section's content
        """
        print("\n" + "="*80)
        print("  GENERATING COMPLETE THESIS-QUALITY REPORT")
        print("="*80)
        print(f"  Participants: {context.get('total_participants')}")
        print(f"  Experts: {context.get('experts')} | Novices: {context.get('novices')}")
        print("="*80)
        print()
        
        report = {}
        
        sections = [
            ('time_analysis', 'Main Study: Time-on-Task'),
            ('accuracy_analysis', 'Main Study: Accuracy'),
            ('satisfaction_analysis', 'Main Study: User Satisfaction'),
            ('expert_novice', 'Expert vs Novice Analysis'),
            ('overall_summary', 'Overall Summary and Key Findings')
        ]
        
        for section_type, section_name in sections:
            print(f"\n{'-'*80}")
            print(f"  {section_name}")
            print(f"{'-'*80}\n")
            
            # Extract relevant data for this section
            section_data = self._prepare_section_data(excel_data, section_type)
            
            # Generate section
            content = self.generate_thesis_section(section_type, section_data, context)
            report[section_type] = content
            
            print()
        
        # Summary
        total_words = sum(len(content.split()) for content in report.values())
        print("\n" + "="*80)
        print("  REPORT GENERATION COMPLETE")
        print("="*80)
        print(f"[+] Total sections: {len(report)}")
        print(f"[+] Total words: {total_words}")
        print(f"[+] Average per section: {total_words // len(report)} words")
        print("="*80)
        print()
        
        return report
    
    def _prepare_section_data(self, excel_data: Dict, section_type: str) -> Dict:
        """Prepare data specific to each section type."""
        # This would extract the relevant portion of excel_data for each section
        # For now, return the full data structure
        return excel_data


def create_thesis_quality_report(excel_path: str, config: Dict) -> Dict[str, str]:
    """
    Main entry point for thesis-quality report generation.
    
    Args:
        excel_path: Path to Excel analysis file
        config: Configuration dictionary
    
    Returns:
        Dictionary with all report sections
    """
    generator = ThesisReportGenerator(config)
    
    if not generator.client:
        print("[!] Cannot generate report: OpenAI not configured")
        return {}
    
    # Extract data from Excel (simplified for now)
    from openpyxl import load_workbook
    
    try:
        workbook = load_workbook(excel_path, data_only=True)
        sheet = workbook['Expert_Novice_Analysis']
        
        # Get context
        context = _extract_context(sheet)
        
        # Get all data
        excel_data = _extract_all_data(sheet)
        
        workbook.close()
        
        # Generate report
        return generator.generate_complete_thesis_report(excel_data, context)
        
    except Exception as e:
        print(f"[!] ERROR: {e}")
        import traceback
        traceback.print_exc()
        return {}


def _extract_context(sheet) -> Dict:
    """Extract experimental context."""
    expert_count = 0
    novice_count = 0
    
    for row_idx in range(3, sheet.max_row + 1):
        user_id = sheet.cell(row=row_idx, column=1).value
        if not user_id or str(user_id).upper() == "AVERAGE":
            break
        
        binary = sheet.cell(row=row_idx, column=3).value
        if binary:
            if str(binary).lower() == 'expert':
                expert_count += 1
            else:
                novice_count += 1
    
    return {
        'total_participants': expert_count + novice_count,
        'experts': expert_count,
        'novices': novice_count
    }


def _extract_all_data(sheet) -> Dict:
    """Extract all relevant data from sheet."""
    # Simplified - extract key statistics
    data = {
        'note': 'Data extracted from Excel analysis',
        'sheet_name': sheet.title
    }
    return data


