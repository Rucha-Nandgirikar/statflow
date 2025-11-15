"""
AI Insights Module
Contains functions for generating AI-powered insights using OpenAI API.
"""

import re
from datetime import datetime
from openpyxl.styles import Font, PatternFill, Alignment

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("[!] OpenAI library not available. Install with: pip install openai")


def generate_ai_insights(workbook, data, columns, config):
    """
    Generate AI insights using OpenAI API and add them to the workbook.
    
    Args:
        workbook: The Excel workbook object
        data: List of dictionaries containing the experimental data
        columns: List of column names in the dataset
        config: Configuration dictionary containing OpenAI settings
    
    Returns:
        bool: True if insights were generated successfully, False otherwise
    """
    if not OPENAI_AVAILABLE:
        print("[!] OpenAI library not available. Skipping AI insights generation.")
        return False
    
    if not config.get('openai', {}).get('enabled', False):
        print("[!] AI insights generation is disabled in config.")
        return False
    
    print("[*] Generating AI insights...")
    
    try:
        client = OpenAI(api_key=config['openai']['api_key'])
        
        # Extract key statistics for AI analysis
        def get_average_value(col_name):
            """Helper to get average value from data."""
            if col_name in columns:
                values = [row[col_name] for row in data if row[col_name] is not None]
                return sum(values) / len(values) if values else 0
            return 0
        
        # Calculate key metrics
        stats = {
            'total_participants': len(data),
            'experts': sum(1 for r in data if r['pre_test_binary'] == 'expert'),
            'novices': sum(1 for r in data if r['pre_test_binary'] == 'novice'),
            'time': {
                'ssd_avg': get_average_value('AVG_TIME_SSD'),
                'alt_avg': get_average_value('AVG_TIME_ALT'),
                'expert_overall': sum([data[i]['AVG_OVERALL_TIME'] for i in range(len(data)) if data[i]['pre_test_binary'] == 'expert']) / max(sum(1 for r in data if r['pre_test_binary'] == 'expert'), 1),
                'novice_overall': sum([data[i]['AVG_OVERALL_TIME'] for i in range(len(data)) if data[i]['pre_test_binary'] == 'novice']) / max(sum(1 for r in data if r['pre_test_binary'] == 'novice'), 1),
            },
            'accuracy': {
                'ssd_avg': get_average_value('AVG_ACC_SSD'),
                'alt_avg': get_average_value('AVG_ACC_ALT'),
                'expert_overall': sum([data[i]['AVG_OVERALL_ACC'] for i in range(len(data)) if data[i]['pre_test_binary'] == 'expert']) / max(sum(1 for r in data if r['pre_test_binary'] == 'expert'), 1),
                'novice_overall': sum([data[i]['AVG_OVERALL_ACC'] for i in range(len(data)) if data[i]['pre_test_binary'] == 'novice']) / max(sum(1 for r in data if r['pre_test_binary'] == 'novice'), 1),
            },
            'satisfaction': {
                'ssd_avg': get_average_value('AVG_SAT_SSD'),
                'alt_avg': get_average_value('AVG_SAT_ALT'),
                'expert_overall': sum([data[i]['AVG_OVERALL_SAT'] for i in range(len(data)) if data[i]['pre_test_binary'] == 'expert']) / max(sum(1 for r in data if r['pre_test_binary'] == 'expert'), 1),
                'novice_overall': sum([data[i]['AVG_OVERALL_SAT'] for i in range(len(data)) if data[i]['pre_test_binary'] == 'novice']) / max(sum(1 for r in data if r['pre_test_binary'] == 'novice'), 1),
            }
        }
        
        # Build comprehensive prompt
        prompt = f"""You are a data analyst specialized in user experience research. Analyze the following experimental results and provide detailed insights.

EXPERIMENT OVERVIEW:
- Total Participants: {stats['total_participants']} ({stats['experts']} experts, {stats['novices']} novices)
- Comparison: SSD (graphs 1-5) vs ALT (graphs 6-10) visualizations
- Measured: Time, Accuracy, and Satisfaction across 5 graph types (EQU, STU, GOA, PAT, ENR)

KEY FINDINGS:

TIME ANALYSIS:
- Average Time SSD: {stats['time']['ssd_avg']:.2f} seconds
- Average Time ALT: {stats['time']['alt_avg']:.2f} seconds
- Expert Overall Time: {stats['time']['expert_overall']:.2f} seconds
- Novice Overall Time: {stats['time']['novice_overall']:.2f} seconds

ACCURACY ANALYSIS:
- Average Accuracy SSD: {stats['accuracy']['ssd_avg']:.2f}
- Average Accuracy ALT: {stats['accuracy']['alt_avg']:.2f}
- Expert Overall Accuracy: {stats['accuracy']['expert_overall']:.2f}
- Novice Overall Accuracy: {stats['accuracy']['novice_overall']:.2f}

SATISFACTION ANALYSIS:
- Average Satisfaction SSD: {stats['satisfaction']['ssd_avg']:.2f}
- Average Satisfaction ALT: {stats['satisfaction']['alt_avg']:.2f}
- Expert Overall Satisfaction: {stats['satisfaction']['expert_overall']:.2f}
- Novice Overall Satisfaction: {stats['satisfaction']['novice_overall']:.2f}

Please provide:
1. KEY INSIGHTS: Main findings about SSD vs ALT performance
2. EXPERT VS NOVICE: How expertise level affects the metrics
3. RECOMMENDATIONS: Which visualization approach (SSD or ALT) is better and for whom
4. PRACTICAL IMPLICATIONS: What do these results mean for real-world applications
5. AREAS FOR FURTHER INVESTIGATION: What questions remain unanswered

Format your response in clear sections with bullet points."""

        # Call OpenAI API
        response = client.chat.completions.create(
            model=config['openai'].get('model', 'gpt-4o-mini'),
            messages=[
                {"role": "system", "content": "You are an expert data analyst specializing in user experience research and data visualization studies."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        insights = response.choices[0].message.content
        
        # Create AI Insights sheet (remove old sheet if it exists)
        if "AI_Insights" in workbook.sheetnames:
            del workbook["AI_Insights"]
        if "AI_Insights_Expert_Novice" in workbook.sheetnames:
            del workbook["AI_Insights_Expert_Novice"]
        
        insights_sheet = workbook.create_sheet("AI_Insights", 1)  # Insert as second sheet
        
        # Add title
        insights_sheet.merge_cells('A1:H1')
        title_cell = insights_sheet['A1']
        title_cell.value = "AI-GENERATED INSIGHTS"
        title_cell.font = Font(bold=True, size=16, color="FFFFFF")
        title_cell.fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        title_cell.alignment = Alignment(horizontal="center", vertical="center")
        
        # Add timestamp
        insights_sheet['A2'] = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        insights_sheet['A2'].font = Font(italic=True, size=10)
        
        # Add statistics summary
        insights_sheet['A4'] = "EXPERIMENT STATISTICS"
        insights_sheet['A4'].font = Font(bold=True, size=12)
        
        stats_data = [
            ["Metric", "Value"],
            ["Total Participants", stats['total_participants']],
            ["Experts", stats['experts']],
            ["Novices", stats['novices']],
            ["", ""],
            ["TIME METRICS", ""],
            ["Avg Time SSD", f"{stats['time']['ssd_avg']:.2f}s"],
            ["Avg Time ALT", f"{stats['time']['alt_avg']:.2f}s"],
            ["Expert Time", f"{stats['time']['expert_overall']:.2f}s"],
            ["Novice Time", f"{stats['time']['novice_overall']:.2f}s"],
            ["", ""],
            ["ACCURACY METRICS", ""],
            ["Avg Accuracy SSD", f"{stats['accuracy']['ssd_avg']:.2f}"],
            ["Avg Accuracy ALT", f"{stats['accuracy']['alt_avg']:.2f}"],
            ["Expert Accuracy", f"{stats['accuracy']['expert_overall']:.2f}"],
            ["Novice Accuracy", f"{stats['accuracy']['novice_overall']:.2f}"],
            ["", ""],
            ["SATISFACTION METRICS", ""],
            ["Avg Satisfaction SSD", f"{stats['satisfaction']['ssd_avg']:.2f}"],
            ["Avg Satisfaction ALT", f"{stats['satisfaction']['alt_avg']:.2f}"],
            ["Expert Satisfaction", f"{stats['satisfaction']['expert_overall']:.2f}"],
            ["Novice Satisfaction", f"{stats['satisfaction']['novice_overall']:.2f}"],
        ]
        
        for idx, row_data in enumerate(stats_data, start=5):
            for col_idx, value in enumerate(row_data, start=1):
                cell = insights_sheet.cell(row=idx, column=col_idx)
                cell.value = value
                if col_idx == 1 and value and value.isupper():
                    cell.font = Font(bold=True)
        
        # Add AI insights
        insights_sheet['D4'] = "AI ANALYSIS"
        insights_sheet['D4'].font = Font(bold=True, size=12, color="FFFFFF")
        insights_sheet['D4'].fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
        
        # Split insights into lines and add to cells
        insight_lines = insights.split('\n')
        for idx, line in enumerate(insight_lines, start=5):
            cell = insights_sheet.cell(row=idx, column=4)
            
            # Check if line contains markdown bold formatting
            # Pattern to find **text** (bold in markdown)
            bold_pattern = r'\*\*([^*]+)\*\*'
            
            # Remove the markdown asterisks but track if we should make it bold
            clean_line = re.sub(bold_pattern, r'\1', line)
            cell.value = clean_line
            
            # If the entire line was bold (started and ended with **), make cell bold
            if line.strip().startswith('**') and line.strip().endswith('**') and line.count('**') >= 2:
                cell.font = Font(bold=True, size=11)
            # If line contains any bold markers, check if it's a header/important text
            elif '**' in line:
                # For lines with bold text in them, make the cell bold if it looks like a header
                if len(clean_line.strip()) < 100 and ':' in clean_line:
                    cell.font = Font(bold=True, size=11)
                else:
                    cell.font = Font(size=10)
            else:
                cell.font = Font(size=10)
            
            cell.alignment = Alignment(wrap_text=True, vertical='top')
        
        # Adjust column widths
        insights_sheet.column_dimensions['A'].width = 25
        insights_sheet.column_dimensions['B'].width = 15
        insights_sheet.column_dimensions['D'].width = 80
        insights_sheet.column_dimensions['E'].width = 15
        insights_sheet.column_dimensions['F'].width = 15
        insights_sheet.column_dimensions['G'].width = 15
        insights_sheet.column_dimensions['H'].width = 15
        
        print("[+] AI insights generated successfully")
        return True
        
    except Exception as e:
        print(f"[!] Error generating AI insights: {e}")
        print("    Continuing without AI insights...")
        return False

