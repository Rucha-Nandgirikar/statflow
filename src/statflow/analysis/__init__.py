"""
Analysis modules for Excel export functionality.
This package contains modular components for statistical analysis, AI insights, and table generation.
"""

from .statistical_analysis import create_ttest_table, create_ssd_vs_alt_ttest_table
from .ai_insights import generate_ai_insights
from .table_generators import create_avg_metric_table, create_section_summary_table, create_avg_gq_table
from .word_generator import generate_word_report, generate_word_report_with_real_data
from .ai_report_agent import ReportAnalysisAgent, generate_ai_powered_report
from .comprehensive_report_generator import create_comprehensive_word_report, create_comprehensive_markdown_report
from .thesis_report_generator import ThesisReportGenerator, create_thesis_quality_report

# LangChain imports commented out due to dependency issues
# from .langchain_report_agents import ProfessionalReportAgentSystem, create_langchain_professional_report
# from .langchain_word_generator import create_professional_langchain_report

__all__ = [
    'create_ttest_table',
    'create_ssd_vs_alt_ttest_table',
    'generate_ai_insights',
    'create_avg_metric_table',
    'create_section_summary_table',
    'create_avg_gq_table',
    'generate_word_report',
    'generate_word_report_with_real_data',
    'ReportAnalysisAgent',
    'generate_ai_powered_report',
    'create_comprehensive_word_report',
    'create_comprehensive_markdown_report',
    'ThesisReportGenerator',
    'create_thesis_quality_report'
]


