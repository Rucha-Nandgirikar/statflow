"""MCP Server for MySQL to Excel Integration - SIMPLIFIED VERSION.

This server provides 3 essential tools:
1. run_complete_analysis - Complete workflow (DB → Excel → Report)
2. generate_analysis_excel - DB → Excel only
3. generate_thesis_report - Excel → Report only

Plus 1 resource:
- experimental_data - Read-only access to database participant data
"""

import json
import logging
import os
from datetime import datetime
from typing import Any, Optional
import sys

import mysql.connector
from mysql.connector import Error
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import pandas as pd

from mcp.server import Server
from mcp.types import Tool, TextContent, Resource
import mcp.server.stdio

# Import analysis modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from statflow.query_builder import QueryBuilder
from statflow.analysis import (
    generate_word_report_with_real_data,
    generate_ai_insights
)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("statflow")


def run_complete_analysis_workflow(config_path: str = "config.json", generate_report: bool = True) -> dict:
    """Run the complete experiment analysis and generate Excel + optional Word report.
    
    Args:
        config_path: Path to config.json (default: "config.json")
        generate_report: Whether to generate thesis report after Excel (default: True)
    
    Returns:
        dict with success status, file paths, and summary statistics
    """
    try:
        # Load configuration
        if not os.path.exists(config_path):
            return {
                "success": False,
                "error": f"Configuration file not found: {config_path}"
            }
        
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        # Import run_analysis functionality
        from run_analysis import run_combined_query, export_to_excel
        
        # Run the combined query
        logger.info("Running combined query across all databases...")
        columns, data, query_builder = run_combined_query(config)
        
        if columns is None or data is None:
            return {
                "success": False,
                "error": "Failed to fetch data from databases. Check database connections and credentials."
            }
        
        # Prepare output paths
        output_dir = config.get('excel_output', {}).get('default_path', 'F:\\experiment_results')
        
        # Create output directory if needed
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            logger.info(f"Created output directory: {output_dir}")
        
        excel_path = os.path.join(output_dir, "experiment_analysis.xlsx")
        
        # Export to Excel with all analysis tables
        logger.info(f"Exporting to Excel: {excel_path}")
        export_to_excel(columns, data, excel_path, query_builder)
        
        logger.info(f"✓ Excel file generated: {excel_path}")
        
        # Extract summary statistics
        expert_count = sum(1 for row in data if row[2] == 'expert')
        novice_count = sum(1 for row in data if row[2] == 'novice')
        
        # Count participants per database
        db_breakdown = {}
        for row in data:
            user_id = str(row[0])
            prefix = user_id.split('_')[0]
            if prefix not in db_breakdown:
                db_breakdown[prefix] = {'experts': 0, 'novices': 0, 'total': 0}
            
            db_breakdown[prefix]['total'] += 1
            if row[2] == 'expert':
                db_breakdown[prefix]['experts'] += 1
            else:
                db_breakdown[prefix]['novices'] += 1
        
        result = {
            "success": True,
            "message": "Analysis completed successfully",
            "files": {
                "excel": excel_path,
                "word": None
            },
            "summary": {
                "total_participants": len(data),
                "experts": expert_count,
                "novices": novice_count,
                "databases_analyzed": len(query_builder.db_configs),
                "database_breakdown": db_breakdown
            }
        }
        
        # Generate thesis report if requested
        if generate_report:
            logger.info("Generating thesis-quality report...")
            report_result = generate_thesis_report_internal(excel_path, config)
            
            if report_result.get("success"):
                result["files"]["word"] = report_result.get("output_path")
                result["message"] += " + Thesis report generated"
                logger.info(f"✓ Report generated: {report_result.get('output_path')}")
            else:
                result["message"] += " (Report generation failed)"
                result["report_error"] = report_result.get("error", "Unknown error")
        
        return result
        
    except Exception as e:
        logger.error(f"Error during analysis: {e}")
        import traceback
        traceback.print_exc()
        return {
            "success": False,
            "error": str(e)
        }


def generate_analysis_excel_only(config_path: str = "config.json", output_path: Optional[str] = None) -> dict:
    """Generate Excel analysis without report.
    
    Args:
        config_path: Path to config.json
        output_path: Optional Excel output path
    
    Returns:
        dict with success status and file path
    """
    # Call the main workflow without report generation
    result = run_complete_analysis_workflow(config_path, generate_report=False)
    
    # Override output path if specified
    if output_path and result.get("success"):
        import shutil
        excel_path = result["files"]["excel"]
        shutil.copy(excel_path, output_path)
        result["files"]["excel"] = output_path
        logger.info(f"Excel file copied to: {output_path}")
    
    return result


def generate_thesis_report_internal(excel_path: str, config: dict, output_path: Optional[str] = None) -> dict:
    """Generate thesis-quality report from Excel file.
    
    Args:
        excel_path: Path to Excel analysis file
        config: Configuration dictionary
        output_path: Optional output path for Word file
    
    Returns:
        dict with success status and output path
    """
    try:
        from statflow.analysis import create_thesis_quality_report
        from docx import Document
        from docx.shared import Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        
        logger.info("Generating thesis-quality report sections...")
        report_sections = create_thesis_quality_report(excel_path, config)
        
        if not report_sections:
            return {
                "success": False,
                "error": "No sections generated. Check OpenAI configuration."
            }
        
        # Determine output path
        if not output_path:
            base_path = os.path.splitext(excel_path)[0]
            output_path = f"{base_path}_THESIS_QUALITY_Report.docx"
        
        # Create Word document
        doc = Document()
        
        # Title page
        title = doc.add_heading('Experimental Analysis Report', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        subtitle = doc.add_paragraph('Thesis-Quality Professional Analysis')
        subtitle_format = subtitle.paragraph_format
        subtitle_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle.runs[0].font.size = Pt(16)
        subtitle.runs[0].font.color.rgb = RGBColor(68, 114, 196)
        
        doc.add_paragraph()
        timestamp = doc.add_paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}")
        timestamp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        timestamp.runs[0].font.size = Pt(10)
        timestamp.runs[0].font.italic = True
        
        doc.add_page_break()
        
        # Add each section
        section_titles = {
            'time_analysis': 'Main Study: Time-on-Task',
            'accuracy_analysis': 'Main Study: Accuracy',
            'satisfaction_analysis': 'Main Study: User Satisfaction',
            'expert_novice': 'Expert vs Novice Analysis',
            'overall_summary': 'Overall Summary and Key Findings'
        }
        
        for section_key, section_title in section_titles.items():
            if section_key in report_sections:
                doc.add_heading(section_title, 1)
                
                # Add section content
                content = report_sections[section_key]
                lines = content.split('\n')
                
                for line in lines:
                    line = line.strip()
                    if not line:
                        continue
                    
                    # Handle markdown headings
                    if line.startswith('## '):
                        doc.add_heading(line[3:], 2)
                    elif line.startswith('# '):
                        doc.add_heading(line[2:], 1)
                    else:
                        doc.add_paragraph(line)
                
                doc.add_page_break()
        
        # Save document
        doc.save(output_path)
        
        total_words = sum(len(content.split()) for content in report_sections.values())
        
        return {
            "success": True,
            "output_path": output_path,
            "format": "word",
            "sections_generated": len(report_sections),
            "total_words": total_words,
            "ai_enabled": config.get('openai', {}).get('enabled', False),
            "message": f"Thesis-quality report generated with {total_words} words across {len(report_sections)} sections!"
        }
        
    except Exception as e:
        logger.error(f"Error generating thesis report: {e}")
        import traceback
        traceback.print_exc()
        return {
            "success": False,
            "error": str(e)
        }


def load_config_from_multiple_locations() -> dict:
    """Try to load config.json from multiple locations."""
    config_paths = [
        "config.json",
        "F:\\mcp_excel_mysql_db_integration\\config.json",
        os.path.join(os.path.dirname(__file__), "..", "..", "config.json")
    ]
    
    for config_path in config_paths:
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                logger.info(f"Loaded config from: {config_path}")
                return json.load(f)
    
    logger.warning(f"config.json not found in any of these locations: {config_paths}")
    return {}


def get_experimental_data() -> dict:
    """Fetch experimental data from configured databases (for Resource)."""
    try:
        config = load_config_from_multiple_locations()
        
        if not config:
            return {
                "success": False,
                "error": "Configuration file not found"
            }
        
        from run_analysis import run_combined_query
        
        logger.info("Fetching experimental data from databases...")
        columns, data, query_builder = run_combined_query(config)
        
        if columns is None or data is None:
            return {
                "success": False,
                "error": "Failed to fetch data from databases"
            }
        
        # Convert to structured format
        participants = []
        for row in data:
            participant = dict(zip(columns, row))
            participants.append(participant)
        
        # Extract summary
        expert_count = sum(1 for p in participants if p.get('pre_test_binary') == 'expert')
        novice_count = sum(1 for p in participants if p.get('pre_test_binary') == 'novice')
        
        return {
            "success": True,
            "data": {
                "participants": participants,
                "summary": {
                    "total": len(participants),
                    "experts": expert_count,
                    "novices": novice_count
                }
            }
        }
        
    except Exception as e:
        logger.error(f"Error fetching experimental data: {e}")
        return {
            "success": False,
            "error": str(e)
        }


# Create MCP server
server = Server("statflow")


@server.list_resources()
async def list_resources() -> list[Resource]:
    """List available resources."""
    return [
        Resource(
            uri="experimental://data/participants",
            name="Experimental Participant Data",
            description="Read-only access to participant data from all configured databases. Includes demographics, test scores, time, accuracy, and satisfaction data.",
            mimeType="application/json"
        )
    ]


@server.read_resource()
async def read_resource(uri: str) -> str:
    """Read a resource."""
    if uri == "experimental://data/participants":
        result = get_experimental_data()
        return json.dumps(result, indent=2)
    else:
        raise ValueError(f"Unknown resource URI: {uri}")


@server.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools - SIMPLIFIED to 3 essential tools."""
    return [
        Tool(
            name="run_complete_analysis",
            description="🎯 COMPLETE WORKFLOW: Run the entire experiment analysis from start to finish. Fetches data from all configured databases → Generates Excel with comprehensive analysis tables → Creates thesis-quality Word report. This is the all-in-one tool.",
            inputSchema={
                "type": "object",
                "properties": {
                    "config_path": {
                        "type": "string",
                        "description": "Path to config.json file (default: 'config.json')",
                        "default": "config.json"
                    },
                    "generate_report": {
                        "type": "boolean",
                        "description": "Whether to generate thesis report after Excel (default: true)",
                        "default": True
                    }
                }
            }
        ),
        Tool(
            name="generate_analysis_excel",
            description="📊 DB → EXCEL: Fetch participant data from configured databases and export to Excel with comprehensive analysis tables (demographics, time scores, accuracy, satisfaction, graph questions). Stops at Excel generation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "config_path": {
                        "type": "string",
                        "description": "Path to config.json file (default: 'config.json')",
                        "default": "config.json"
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Optional Excel output path (auto-generated if not provided)"
                    }
                }
            }
        ),
        Tool(
            name="generate_thesis_report",
            description="📚 EXCEL → REPORT: Generate a professional academic report at Master's thesis standard from an existing Excel analysis file. Creates 7,000+ word document with formal academic language, complete statistical reporting (t-tests, p-values, effect sizes), proper chapter structure (Section 4.1, 4.2, etc.). Requires OpenAI API.",
            inputSchema={
                "type": "object",
                "properties": {
                    "excel_path": {
                        "type": "string",
                        "description": "Path to the Excel analysis file"
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Optional path for the output Word report (auto-generated if not provided)"
                    }
                },
                "required": ["excel_path"]
            }
        )
    ]


@server.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls."""
    try:
        if name == "run_complete_analysis":
            result = run_complete_analysis_workflow(
                config_path=arguments.get("config_path", "config.json"),
                generate_report=arguments.get("generate_report", True)
            )
        
        elif name == "generate_analysis_excel":
            result = generate_analysis_excel_only(
                config_path=arguments.get("config_path", "config.json"),
                output_path=arguments.get("output_path")
            )
        
        elif name == "generate_thesis_report":
            config = load_config_from_multiple_locations()
            result = generate_thesis_report_internal(
                excel_path=arguments["excel_path"],
                config=config,
                output_path=arguments.get("output_path")
            )
        
        else:
            result = {
                "success": False,
                "error": f"Unknown tool: {name}"
            }
        
        return [TextContent(type="text", text=json.dumps(result, indent=2))]
        
    except Exception as e:
        logger.error(f"Error executing tool '{name}': {e}")
        import traceback
        traceback.print_exc()
        return [TextContent(
            type="text",
            text=json.dumps({
                "success": False,
                "error": str(e),
                "traceback": traceback.format_exc()
            }, indent=2)
        )]


async def main():
    """Run the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

