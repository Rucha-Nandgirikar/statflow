"""
Table Generation Module
Contains functions for generating various types of tables (average metrics, section summaries).
"""

from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as gcl


def create_avg_metric_table(sheet, start_row, start_col, columns, data_start_row, data_end_row, 
                            metric_type, title, title_color, header_color):
    """
    Create average metric table for each graph type.
    
    Args:
        sheet: The Excel worksheet to write to
        start_row: Starting row for the table
        start_col: Starting column for the table
        columns: List of all column names in the dataset
        data_start_row: Starting row of data for averaging
        data_end_row: Ending row of data for averaging
        metric_type: Type of metric ('TIME', 'ACCURACY', or 'SATISFACTION')
        title: Title for the table
        title_color: Background color for the title
        header_color: Background color for column headers
    
    Returns:
        int: The next available row after the table
    """
    current_row = start_row
    
    # Title
    cell = sheet.cell(row=current_row, column=start_col)
    cell.value = title
    cell.font = Font(bold=True, size=12, color="FFFFFF")
    cell.fill = PatternFill(start_color=title_color, end_color=title_color, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
    sheet.merge_cells(start_row=current_row, start_column=start_col, 
                    end_row=current_row, end_column=start_col+10)
    current_row += 2
    
    # Graph type mapping
    graph_types = ['EQU', 'STU', 'GOA', 'PAT', 'ENR']
    
    # Mapping of graph types to column names based on metric type
    if metric_type == 'TIME':
        graph_col_mapping = {
            'EQU': ('TIME_EQU_1', 'TIME_EQU_6'),
            'STU': ('TIME_STU_2', 'TIME_STU_7'),
            'GOA': ('TIME_GOA_3', 'TIME_GOA_8'),
            'PAT': ('TIME_PAT_4', 'TIME_PAT_9'),
            'ENR': ('TIME_ENR_5', 'TIME_ENR_10')
        }
        label = "Avg Time (sec)"
    elif metric_type == 'ACCURACY':
        graph_col_mapping = {
            'EQU': ('ACC_EQU_1', 'ACC_EQU_6'),
            'STU': ('ACC_STU_2', 'ACC_STU_7'),
            'GOA': ('ACC_GOA_3', 'ACC_GOA_8'),
            'PAT': ('ACC_PAT_4', 'ACC_PAT_9'),
            'ENR': ('ACC_ENR_5', 'ACC_ENR_10')
        }
        label = "Avg Accuracy"
    elif metric_type == 'SATISFACTION':
        graph_col_mapping = {
            'EQU': ('SAT_EQU_1', 'SAT_EQU_6'),
            'STU': ('SAT_STU_2', 'SAT_STU_7'),
            'GOA': ('SAT_GOA_3', 'SAT_GOA_8'),
            'PAT': ('SAT_PAT_4', 'SAT_PAT_9'),
            'ENR': ('SAT_ENR_5', 'SAT_ENR_10')
        }
        label = "Avg Satisfaction"
    
    # Row 1: Graph type headers (each spans 2 columns for SSD and ALT)
    # First cell: "Charts" header
    cell_charts = sheet.cell(row=current_row, column=start_col)
    cell_charts.value = "Charts"
    cell_charts.font = Font(bold=True, color="FFFFFF", size=10)
    cell_charts.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
    cell_charts.alignment = Alignment(horizontal="center", vertical="center")
    cell_charts.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                               top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx, graph_type in enumerate(graph_types):
        col_offset = idx * 2 + 1
        cell = sheet.cell(row=current_row, column=start_col+col_offset)
        cell.value = graph_type
        cell.font = Font(bold=True, color="FFFFFF", size=10)
        cell.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
        sheet.merge_cells(start_row=current_row, start_column=start_col+col_offset, 
                        end_row=current_row, end_column=start_col+col_offset+1)
        # Add borders
        for c in [start_col+col_offset, start_col+col_offset+1]:
            sheet.cell(row=current_row, column=c).border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                       top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # Row 2: SSD/ALT headers
    cell_version = sheet.cell(row=current_row, column=start_col)
    cell_version.value = "Chart Type"
    cell_version.font = Font(bold=True, color="FFFFFF", size=9)
    cell_version.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
    cell_version.alignment = Alignment(horizontal="center", vertical="center")
    cell_version.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx in range(5):  # 5 graph types
        col_offset = idx * 2 + 1
        # SSD
        cell_ssd = sheet.cell(row=current_row, column=start_col+col_offset)
        cell_ssd.value = "SSD"
        cell_ssd.font = Font(bold=True, color="FFFFFF", size=9)
        cell_ssd.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell_ssd.alignment = Alignment(horizontal="center", vertical="center")
        cell_ssd.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                top=Side(style='thin'), bottom=Side(style='thin'))
        # ALT
        cell_alt = sheet.cell(row=current_row, column=start_col+col_offset+1)
        cell_alt.value = "ALT"
        cell_alt.font = Font(bold=True, color="FFFFFF", size=9)
        cell_alt.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell_alt.alignment = Alignment(horizontal="center", vertical="center")
        cell_alt.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # Row 3: Data row with averages
    cell_label = sheet.cell(row=current_row, column=start_col)
    cell_label.value = label
    cell_label.font = Font(bold=True, size=10)
    cell_label.alignment = Alignment(horizontal="left", vertical="center")
    cell_label.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                              top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx, graph_type in enumerate(graph_types):
        col_offset = idx * 2 + 1
        ssd_col, alt_col = graph_col_mapping[graph_type]
        
        # SSD average
        if ssd_col in columns:
            ssd_col_idx = columns.index(ssd_col) + 1
            ssd_col_letter = gcl(ssd_col_idx)
            cell_ssd = sheet.cell(row=current_row, column=start_col+col_offset)
            cell_ssd.value = f'=AVERAGE({ssd_col_letter}${data_start_row}:{ssd_col_letter}${data_end_row})'
            cell_ssd.number_format = '0.00'
            cell_ssd.alignment = Alignment(horizontal="center", vertical="center")
            cell_ssd.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                    top=Side(style='thin'), bottom=Side(style='thin'))
        
        # ALT average
        if alt_col in columns:
            alt_col_idx = columns.index(alt_col) + 1
            alt_col_letter = gcl(alt_col_idx)
            cell_alt = sheet.cell(row=current_row, column=start_col+col_offset+1)
            cell_alt.value = f'=AVERAGE({alt_col_letter}${data_start_row}:{alt_col_letter}${data_end_row})'
            cell_alt.number_format = '0.00'
            cell_alt.alignment = Alignment(horizontal="center", vertical="center")
            cell_alt.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin'))
    
    current_row += 1
    
    # Row 4: T-Test row (TTEST comparing ALT vs SSD with type=1, tails=1)
    # Each graph type gets ONE merged cell spanning SSD and ALT columns
    cell_ttest_label = sheet.cell(row=current_row, column=start_col)
    cell_ttest_label.value = "T-Test (p-value)"
    cell_ttest_label.font = Font(bold=True, size=10)
    cell_ttest_label.alignment = Alignment(horizontal="left", vertical="center")
    cell_ttest_label.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                     top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx, graph_type in enumerate(graph_types):
        col_offset = idx * 2 + 1
        ssd_col, alt_col = graph_col_mapping[graph_type]
        
        # T-Test merged across SSD and ALT columns (comparing ALT vs SSD)
        if ssd_col in columns and alt_col in columns:
            ssd_col_idx = columns.index(ssd_col) + 1
            ssd_col_letter = gcl(ssd_col_idx)
            alt_col_idx = columns.index(alt_col) + 1
            alt_col_letter = gcl(alt_col_idx)
            
            # Merge cells for this graph type (spans SSD and ALT columns)
            sheet.merge_cells(start_row=current_row, start_column=start_col+col_offset,
                            end_row=current_row, end_column=start_col+col_offset+1)
            
            # Put TTEST formula in the merged cell
            cell_ttest = sheet.cell(row=current_row, column=start_col+col_offset)
            cell_ttest.value = f'=IFERROR(TTEST({alt_col_letter}${data_start_row}:{alt_col_letter}${data_end_row},{ssd_col_letter}${data_start_row}:{ssd_col_letter}${data_end_row},1,1),"N/A")'
            cell_ttest.number_format = '0.0000'
            cell_ttest.alignment = Alignment(horizontal="center", vertical="center")
            cell_ttest.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                      top=Side(style='thin'), bottom=Side(style='thin'))
            
            # Apply border to the second cell in the merge as well
            cell_ttest_alt = sheet.cell(row=current_row, column=start_col+col_offset+1)
            cell_ttest_alt.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                          top=Side(style='thin'), bottom=Side(style='thin'))
    
    current_row += 1
    return current_row


def create_section_summary_table(sheet, start_row, start_col, columns, average_row_num,
                                metric_type, title, title_color, header_color, data_start_row=3, data_end_row=25):
    """
    Create SSD vs ALT summary for a specific metric.
    
    Args:
        sheet: The Excel worksheet to write to
        start_row: Starting row for the table
        start_col: Starting column for the table
        columns: List of all column names in the dataset
        average_row_num: Row number containing the average values
        metric_type: Type of metric ('TIME', 'ACCURACY', or 'SATISFACTION')
        title: Title for the table
        title_color: Background color for the title
        header_color: Background color for column headers
        data_start_row: Starting row of data for T-Test (default: 3)
        data_end_row: Ending row of data for T-Test (default: 25)
    
    Returns:
        int: The next available row after the table
    """
    current_row = start_row
    
    # Title
    cell = sheet.cell(row=current_row, column=start_col)
    cell.value = title
    cell.font = Font(bold=True, size=12, color="FFFFFF")
    cell.fill = PatternFill(start_color=title_color, end_color=title_color, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
    sheet.merge_cells(start_row=current_row, start_column=start_col, 
                    end_row=current_row, end_column=start_col+1)
    current_row += 2
    
    # Column headers
    headers = ['Version', 'Overall Avg']
    for col_idx, header in enumerate(headers):
        cell = sheet.cell(row=current_row, column=start_col+col_idx)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF", size=10)
        cell.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                           top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # Determine column names based on metric type
    if metric_type == 'TIME':
        ssd_col_name = 'AVG_TIME_SSD'
        alt_col_name = 'AVG_TIME_ALT'
    elif metric_type == 'ACCURACY':
        ssd_col_name = 'AVG_ACC_SSD'
        alt_col_name = 'AVG_ACC_ALT'
    elif metric_type == 'SATISFACTION':
        ssd_col_name = 'AVG_SAT_SSD'
        alt_col_name = 'AVG_SAT_ALT'
    
    # SSD row
    cell_ssd_label = sheet.cell(row=current_row, column=start_col)
    cell_ssd_label.value = "SSD"
    cell_ssd_label.font = Font(bold=True, size=10)
    cell_ssd_label.alignment = Alignment(horizontal="center", vertical="center")
    cell_ssd_label.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                  top=Side(style='thin'), bottom=Side(style='thin'))
    
    # Value cell for SSD
    cell_ssd = sheet.cell(row=current_row, column=start_col+1)
    if ssd_col_name in columns:
        ssd_col_idx = columns.index(ssd_col_name) + 1
        ssd_col_letter = gcl(ssd_col_idx)
        # Reference the value from the AVERAGE row (orange row)
        cell_ssd.value = f'={ssd_col_letter}${average_row_num}'
    else:
        # If column not found, put placeholder
        cell_ssd.value = "N/A"
    cell_ssd.number_format = '0.00'
    cell_ssd.alignment = Alignment(horizontal="center", vertical="center")
    cell_ssd.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                            top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # ALT row
    cell_alt_label = sheet.cell(row=current_row, column=start_col)
    cell_alt_label.value = "ALT"
    cell_alt_label.font = Font(bold=True, size=10)
    cell_alt_label.alignment = Alignment(horizontal="center", vertical="center")
    cell_alt_label.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                  top=Side(style='thin'), bottom=Side(style='thin'))
    
    # Value cell for ALT
    cell_alt = sheet.cell(row=current_row, column=start_col+1)
    if alt_col_name in columns:
        alt_col_idx = columns.index(alt_col_name) + 1
        alt_col_letter = gcl(alt_col_idx)
        # Reference the value from the AVERAGE row (orange row)
        cell_alt.value = f'={alt_col_letter}${average_row_num}'
    else:
        # If column not found, put placeholder
        cell_alt.value = "N/A"
    cell_alt.number_format = '0.00'
    cell_alt.alignment = Alignment(horizontal="center", vertical="center")
    cell_alt.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                            top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # T-Test row - comparing aggregate SSD vs ALT columns
    cell_ttest_label = sheet.cell(row=current_row, column=start_col)
    cell_ttest_label.value = "T-Test (p-value)"
    cell_ttest_label.font = Font(bold=True, size=10)
    cell_ttest_label.alignment = Alignment(horizontal="center", vertical="center")
    cell_ttest_label.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                     top=Side(style='thin'), bottom=Side(style='thin'))
    
    # Calculate T-Test between aggregate SSD and ALT columns
    cell_ttest = sheet.cell(row=current_row, column=start_col+1)
    if ssd_col_name in columns and alt_col_name in columns:
        ssd_col_idx = columns.index(ssd_col_name) + 1
        ssd_col_letter = gcl(ssd_col_idx)
        alt_col_idx = columns.index(alt_col_name) + 1
        alt_col_letter = gcl(alt_col_idx)
        # TTEST comparing ALT vs SSD aggregate columns
        cell_ttest.value = f'=IFERROR(TTEST({alt_col_letter}${data_start_row}:{alt_col_letter}${data_end_row},{ssd_col_letter}${data_start_row}:{ssd_col_letter}${data_end_row},1,1),"N/A")'
    else:
        cell_ttest.value = "N/A"
    cell_ttest.number_format = '0.0000'
    cell_ttest.alignment = Alignment(horizontal="center", vertical="center")
    cell_ttest.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                               top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    return current_row


def create_avg_gq_table(sheet, start_row, start_col, columns, data_start_row, data_end_row, 
                        title, title_color, header_color):
    """
    Create average graph questions table for each graph type.
    Shows average performance on GQ1 and GQ2 for each of the 5 graph types (EQU, STU, GOA, PAT, ENR).
    
    Args:
        sheet: The Excel worksheet to write to
        start_row: Starting row for the table
        start_col: Starting column for the table
        columns: List of all column names in the dataset
        data_start_row: Starting row of data for averaging
        data_end_row: Ending row of data for averaging
        title: Title for the table
        title_color: Background color for the title
        header_color: Background color for column headers
    
    Returns:
        int: The next available row after the table
    """
    current_row = start_row
    
    # Title
    cell = sheet.cell(row=current_row, column=start_col)
    cell.value = title
    cell.font = Font(bold=True, size=12, color="FFFFFF")
    cell.fill = PatternFill(start_color=title_color, end_color=title_color, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
    sheet.merge_cells(start_row=current_row, start_column=start_col, 
                    end_row=current_row, end_column=start_col+10)
    current_row += 2
    
    # Graph type mapping
    graph_types = ['EQU', 'STU', 'GOA', 'PAT', 'ENR']
    
    # Mapping of graph types to column names for graph questions
    graph_col_mapping = {
        'EQU': ('GQ_EQU_1_1', 'GQ_EQU_1_2'),
        'STU': ('GQ_STU_2_1', 'GQ_STU_2_2'),
        'GOA': ('GQ_GOA_3_1', 'GQ_GOA_3_2'),
        'PAT': ('GQ_PAT_4_1', 'GQ_PAT_4_2'),
        'ENR': ('GQ_ENR_5_1', 'GQ_ENR_5_2')
    }
    
    # Row 1: Graph type headers (each spans 2 columns for GQ1 and GQ2)
    # First cell: "Charts" header
    cell_charts = sheet.cell(row=current_row, column=start_col)
    cell_charts.value = "Charts"
    cell_charts.font = Font(bold=True, color="FFFFFF", size=10)
    cell_charts.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
    cell_charts.alignment = Alignment(horizontal="center", vertical="center")
    cell_charts.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                               top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx, graph_type in enumerate(graph_types):
        col_offset = idx * 2 + 1
        cell = sheet.cell(row=current_row, column=start_col+col_offset)
        cell.value = graph_type
        cell.font = Font(bold=True, color="FFFFFF", size=10)
        cell.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
        sheet.merge_cells(start_row=current_row, start_column=start_col+col_offset, 
                        end_row=current_row, end_column=start_col+col_offset+1)
        # Add borders
        for c in [start_col+col_offset, start_col+col_offset+1]:
            sheet.cell(row=current_row, column=c).border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                       top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # Row 2: GQ1/GQ2 headers
    cell_question = sheet.cell(row=current_row, column=start_col)
    cell_question.value = "Question"
    cell_question.font = Font(bold=True, color="FFFFFF", size=9)
    cell_question.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
    cell_question.alignment = Alignment(horizontal="center", vertical="center")
    cell_question.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                  top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx in range(5):  # 5 graph types
        col_offset = idx * 2 + 1
        # GQ1
        cell_gq1 = sheet.cell(row=current_row, column=start_col+col_offset)
        cell_gq1.value = "GQ1"
        cell_gq1.font = Font(bold=True, color="FFFFFF", size=9)
        cell_gq1.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell_gq1.alignment = Alignment(horizontal="center", vertical="center")
        cell_gq1.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                top=Side(style='thin'), bottom=Side(style='thin'))
        # GQ2
        cell_gq2 = sheet.cell(row=current_row, column=start_col+col_offset+1)
        cell_gq2.value = "GQ2"
        cell_gq2.font = Font(bold=True, color="FFFFFF", size=9)
        cell_gq2.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell_gq2.alignment = Alignment(horizontal="center", vertical="center")
        cell_gq2.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # Row 3: Data row with averages
    cell_label = sheet.cell(row=current_row, column=start_col)
    cell_label.value = "Avg Score"
    cell_label.font = Font(bold=True, size=10)
    cell_label.alignment = Alignment(horizontal="left", vertical="center")
    cell_label.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                              top=Side(style='thin'), bottom=Side(style='thin'))
    
    for idx, graph_type in enumerate(graph_types):
        col_offset = idx * 2 + 1
        gq1_col, gq2_col = graph_col_mapping[graph_type]
        
        # GQ1 average
        if gq1_col in columns:
            gq1_col_idx = columns.index(gq1_col) + 1
            gq1_col_letter = gcl(gq1_col_idx)
            cell_gq1 = sheet.cell(row=current_row, column=start_col+col_offset)
            cell_gq1.value = f'=AVERAGE({gq1_col_letter}${data_start_row}:{gq1_col_letter}${data_end_row})'
            cell_gq1.number_format = '0.00'
            cell_gq1.alignment = Alignment(horizontal="center", vertical="center")
            cell_gq1.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                    top=Side(style='thin'), bottom=Side(style='thin'))
        
        # GQ2 average
        if gq2_col in columns:
            gq2_col_idx = columns.index(gq2_col) + 1
            gq2_col_letter = gcl(gq2_col_idx)
            cell_gq2 = sheet.cell(row=current_row, column=start_col+col_offset+1)
            cell_gq2.value = f'=AVERAGE({gq2_col_letter}${data_start_row}:{gq2_col_letter}${data_end_row})'
            cell_gq2.number_format = '0.00'
            cell_gq2.alignment = Alignment(horizontal="center", vertical="center")
            cell_gq2.border = Border(left=Side(style='thin'), right=Side(style='thin'),
                                    top=Side(style='thin'), bottom=Side(style='thin'))
    
    current_row += 1
    return current_row

