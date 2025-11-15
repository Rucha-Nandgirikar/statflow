"""
Statistical Analysis Module
Contains functions for generating t-test tables and statistical comparisons.
"""

from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as gcl


def create_ttest_table(sheet, start_row, start_col, title, color, header_color, bg_color, 
                       ssd_graphs_list, alt_graphs_list, columns, expert_start, expert_end, 
                       novice_start, novice_end, aggregate_cols=None, overall_col=None):
    """
    Create a t-test table at specified position.
    
    Args:
        sheet: The Excel worksheet to write to
        start_row: Starting row for the table
        start_col: Starting column for the table
        title: Title of the t-test section (e.g., "TIME T-TEST")
        color: Color for the title background
        header_color: Color for column headers
        bg_color: Background color for section headers
        ssd_graphs_list: List of (column_name, display_name) tuples for SSD graphs
        alt_graphs_list: List of (column_name, display_name) tuples for ALT graphs
        columns: List of all column names in the dataset
        expert_start: Starting row for expert data
        expert_end: Ending row for expert data
        novice_start: Starting row for novice data
        novice_end: Ending row for novice data
        aggregate_cols: Optional list of (column_name, display_name) for aggregate columns
        overall_col: Optional tuple of (column_name, display_name) for overall average
    
    Returns:
        int: The next available row after the table
    """
    current_row = start_row
    
    # Title
    cell = sheet.cell(row=current_row, column=start_col)
    cell.value = title
    cell.font = Font(bold=True, size=12, color="FFFFFF")
    cell.fill = PatternFill(start_color=color, end_color=color, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
    sheet.merge_cells(start_row=current_row, start_column=start_col, 
                    end_row=current_row, end_column=start_col+4)
    current_row += 2
    
    # Table headers
    headers = ['Graph', 'Expert Avg', 'Novice Avg', 'p-value', 'Sig?']
    for col_offset, header in enumerate(headers):
        cell = sheet.cell(row=current_row, column=start_col+col_offset)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF", size=10)
        cell.fill = PatternFill(start_color=header_color, end_color=header_color, fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = Border(left=Side(style='thin'), right=Side(style='thin'), 
                           top=Side(style='thin'), bottom=Side(style='thin'))
    current_row += 1
    
    # SSD Section (only show label if there are ALT graphs to distinguish)
    if alt_graphs_list:
        cell = sheet.cell(row=current_row, column=start_col)
        cell.value = "SSD (1-5)"
        cell.font = Font(bold=True, italic=True, size=10)
        cell.fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        sheet.merge_cells(start_row=current_row, start_column=start_col, 
                        end_row=current_row, end_column=start_col+4)
        current_row += 1
    
    for col_name, display_name in ssd_graphs_list:
        if col_name in columns:
            col_idx = columns.index(col_name) + 1
            col_letter = gcl(col_idx)
            
            sheet.cell(row=current_row, column=start_col).value = display_name
            sheet.cell(row=current_row, column=start_col+1).value = f'=AVERAGE({col_letter}${expert_start}:{col_letter}${expert_end})'
            sheet.cell(row=current_row, column=start_col+1).number_format = '0.00'
            sheet.cell(row=current_row, column=start_col+2).value = f'=AVERAGE({col_letter}${novice_start}:{col_letter}${novice_end})'
            sheet.cell(row=current_row, column=start_col+2).number_format = '0.00'
            sheet.cell(row=current_row, column=start_col+3).value = f'=IFERROR(TTEST({col_letter}${expert_start}:{col_letter}${expert_end},{col_letter}${novice_start}:{col_letter}${novice_end},1,2),"N/A")'
            sheet.cell(row=current_row, column=start_col+3).number_format = '0.0000'
            
            sig_col_letter = gcl(start_col+3)
            sheet.cell(row=current_row, column=start_col+4).value = f'=IF(ISNUMBER({sig_col_letter}{current_row}),IF({sig_col_letter}{current_row}<0.05,"Yes","No"),"N/A")'
            
            for col_offset in range(5):
                sheet.cell(row=current_row, column=start_col+col_offset).border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin'))
                sheet.cell(row=current_row, column=start_col+col_offset).alignment = Alignment(horizontal="center", vertical="center")
            current_row += 1
    
    # Add spacing only if there are ALT graphs to follow
    if alt_graphs_list:
        current_row += 1
    
    # ALT Section (only if there are ALT graphs)
    if alt_graphs_list:
        cell = sheet.cell(row=current_row, column=start_col)
        cell.value = "ALT (6-10)"
        cell.font = Font(bold=True, italic=True, size=10)
        cell.fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        sheet.merge_cells(start_row=current_row, start_column=start_col, 
                        end_row=current_row, end_column=start_col+4)
        current_row += 1
    
    for col_name, display_name in alt_graphs_list:
        if col_name in columns:
            col_idx = columns.index(col_name) + 1
            col_letter = gcl(col_idx)
            
            sheet.cell(row=current_row, column=start_col).value = display_name
            sheet.cell(row=current_row, column=start_col+1).value = f'=AVERAGE({col_letter}${expert_start}:{col_letter}${expert_end})'
            sheet.cell(row=current_row, column=start_col+1).number_format = '0.00'
            sheet.cell(row=current_row, column=start_col+2).value = f'=AVERAGE({col_letter}${novice_start}:{col_letter}${novice_end})'
            sheet.cell(row=current_row, column=start_col+2).number_format = '0.00'
            sheet.cell(row=current_row, column=start_col+3).value = f'=IFERROR(TTEST({col_letter}${expert_start}:{col_letter}${expert_end},{col_letter}${novice_start}:{col_letter}${novice_end},1,2),"N/A")'
            sheet.cell(row=current_row, column=start_col+3).number_format = '0.0000'
            
            sig_col_letter = gcl(start_col+3)
            sheet.cell(row=current_row, column=start_col+4).value = f'=IF(ISNUMBER({sig_col_letter}{current_row}),IF({sig_col_letter}{current_row}<0.05,"Yes","No"),"N/A")'
            
            for col_offset in range(5):
                sheet.cell(row=current_row, column=start_col+col_offset).border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin'))
                sheet.cell(row=current_row, column=start_col+col_offset).alignment = Alignment(horizontal="center", vertical="center")
            current_row += 1
    
    # Add aggregates section if provided
    if aggregate_cols:
        current_row += 1
        
        # Aggregates Section header
        cell = sheet.cell(row=current_row, column=start_col)
        cell.value = "AGGREGATES"
        cell.font = Font(bold=True, italic=True, size=10)
        cell.fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        sheet.merge_cells(start_row=current_row, start_column=start_col, 
                        end_row=current_row, end_column=start_col+4)
        current_row += 1
        
        for col_name, display_name in aggregate_cols:
            if col_name in columns:
                col_idx = columns.index(col_name) + 1
                col_letter = gcl(col_idx)
                
                sheet.cell(row=current_row, column=start_col).value = display_name
                sheet.cell(row=current_row, column=start_col+1).value = f'=AVERAGE({col_letter}${expert_start}:{col_letter}${expert_end})'
                sheet.cell(row=current_row, column=start_col+1).number_format = '0.00'
                sheet.cell(row=current_row, column=start_col+2).value = f'=AVERAGE({col_letter}${novice_start}:{col_letter}${novice_end})'
                sheet.cell(row=current_row, column=start_col+2).number_format = '0.00'
                sheet.cell(row=current_row, column=start_col+3).value = f'=TTEST({col_letter}${expert_start}:{col_letter}${expert_end},{col_letter}${novice_start}:{col_letter}${novice_end},1,2)'
                sheet.cell(row=current_row, column=start_col+3).number_format = '0.0000'
                
                sig_col_letter = gcl(start_col+3)
                sheet.cell(row=current_row, column=start_col+4).value = f'=IF({sig_col_letter}{current_row}<0.05,"Yes","No")'
                
                for col_offset in range(5):
                    sheet.cell(row=current_row, column=start_col+col_offset).border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin'))
                    sheet.cell(row=current_row, column=start_col+col_offset).alignment = Alignment(horizontal="center", vertical="center")
                current_row += 1
    
    # Add Overall Average comparison if provided
    if overall_col:
        current_row += 1
        
        # Overall Average header
        cell = sheet.cell(row=current_row, column=start_col)
        cell.value = "TOTAL OVERALL"
        cell.font = Font(bold=True, italic=True, size=10)
        cell.fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        sheet.merge_cells(start_row=current_row, start_column=start_col, 
                        end_row=current_row, end_column=start_col+4)
        current_row += 1
        
        col_name, display_name = overall_col
        if col_name in columns:
            col_idx = columns.index(col_name) + 1
            col_letter = gcl(col_idx)
            
            sheet.cell(row=current_row, column=start_col).value = display_name
            sheet.cell(row=current_row, column=start_col).font = Font(bold=True, size=10)
            sheet.cell(row=current_row, column=start_col+1).value = f'=AVERAGE({col_letter}${expert_start}:{col_letter}${expert_end})'
            sheet.cell(row=current_row, column=start_col+1).number_format = '0.00'
            sheet.cell(row=current_row, column=start_col+2).value = f'=AVERAGE({col_letter}${novice_start}:{col_letter}${novice_end})'
            sheet.cell(row=current_row, column=start_col+2).number_format = '0.00'
            sheet.cell(row=current_row, column=start_col+3).value = f'=TTEST({col_letter}${expert_start}:{col_letter}${expert_end},{col_letter}${novice_start}:{col_letter}${novice_end},1,2)'
            sheet.cell(row=current_row, column=start_col+3).number_format = '0.0000'
            
            sig_col_letter = gcl(start_col+3)
            sheet.cell(row=current_row, column=start_col+4).value = f'=IF({sig_col_letter}{current_row}<0.05,"Yes","No")'
            
            # Apply yellow highlight to overall row
            for col_offset in range(5):
                sheet.cell(row=current_row, column=start_col+col_offset).fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
                sheet.cell(row=current_row, column=start_col+col_offset).border = Border(
                left=Side(style='thin'), right=Side(style='thin'),
                top=Side(style='thin'), bottom=Side(style='thin'))
                sheet.cell(row=current_row, column=start_col+col_offset).alignment = Alignment(horizontal="center", vertical="center")
        current_row += 1

    return current_row


def create_ssd_vs_alt_ttest_table(sheet, start_row, start_col, metric_name, metric_type, 
                                  color_header, color_alt, data_rows):
    """Create SSD vs ALT paired t-test comparison table.
    
    Args:
        sheet: openpyxl worksheet
        start_row: Starting row number
        start_col: Starting column (A=1, B=2, etc.)
        metric_name: Name of metric (TIME, ACCURACY, SATISFACTION)
        metric_type: Display name (e.g., "TIME PAIRED T-TEST: SSD vs ALT")
        color_header: Header background color (hex)
        color_alt: Alternate row color (hex)
        data_rows: Number of data rows (experts + novices)
    
    Returns:
        Row number after the table
    """
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    
    # Define graph pairs: (SSD column, ALT column, Graph Name)
    # For TIME: TIME_EQU_1 vs TIME_EQU_6, etc.
    # For ACCURACY: ACC_EQU_1 vs ACC_EQU_6, etc.
    # For SATISFACTION: SAT_EQU_1 vs SAT_EQU_6, etc.
    
    graph_pairs = [
        ('EQU', 1, 6),
        ('STU', 2, 7),
        ('GOA', 3, 8),
        ('PAT', 4, 9),
        ('ENR', 5, 10)
    ]
    
    # Map metric type to column prefix
    prefix_map = {
        'TIME': 'TIME',
        'ACCURACY': 'ACC',
        'SATISFACTION': 'SAT'
    }
    prefix = prefix_map.get(metric_name, metric_name)
    
    current_row = start_row
    col_letter = get_column_letter(start_col)
    
    # Add title
    title_cell = sheet[f'{col_letter}{current_row}']
    title_cell.value = f"{metric_type}"
    title_cell.font = Font(bold=True, size=11, color="FFFFFF")
    title_cell.fill = PatternFill(start_color=color_header, end_color=color_header, fill_type="solid")
    title_cell.alignment = Alignment(horizontal="center", vertical="center")
    current_row += 1
    
    # Add headers
    headers = ["Graph", "SSD Mean", "ALT Mean", "p-value", "Sig?"]
    for col_offset, header in enumerate(headers):
        cell = sheet[f'{get_column_letter(start_col + col_offset)}{current_row}']
        cell.value = header
        cell.font = Font(bold=True, size=10, color="FFFFFF")
        cell.fill = PatternFill(start_color=color_header, end_color=color_header, fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    current_row += 1
    thin_border = Border(
        left=Side(style='thin', color='000000'),
        right=Side(style='thin', color='000000'),
        top=Side(style='thin', color='000000'),
        bottom=Side(style='thin', color='000000')
    )
    
    data_start_row = current_row - data_rows + 1  # Calculate where data starts
    data_end_row = current_row + data_rows - 1    # Last row of data
    
    # Add data rows for each graph pair
    for graph_name, ssd_id, alt_id in graph_pairs:
        # Determine column names based on metric
        ssd_col_name = f"{prefix}_{graph_name}_{ssd_id}"
        alt_col_name = f"{prefix}_{graph_name}_{alt_id}"
        
        # Find the column indices in the sheet
        # This requires knowing where these columns are - for now we'll use the actual column letters
        # You'll need to map these based on your actual sheet structure
        
        row = current_row
        
        # Graph name
        cell = sheet[f'{col_letter}{row}']
        cell.value = f"{graph_name}"
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
        
        # SSD Mean formula - AVERAGE of SSD column
        # We need to reference the actual data column (you'll need to adjust this based on your sheet)
        cell = sheet[f'{get_column_letter(start_col + 1)}{row}']
        cell.value = f'=AVERAGE({ssd_col_name}3:{ssd_col_name}{data_end_row})'
        cell.number_format = '0.00'
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
        
        # ALT Mean formula - AVERAGE of ALT column
        cell = sheet[f'{get_column_letter(start_col + 2)}{row}']
        cell.value = f'=AVERAGE({alt_col_name}3:{alt_col_name}{data_end_row})'
        cell.number_format = '0.00'
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
        
        # Paired T-test formula: TTEST(range1, range2, 1, 1)
        # 1 = paired test, 1 = equal variance
        cell = sheet[f'{get_column_letter(start_col + 3)}{row}']
        cell.value = f'=IFERROR(TTEST({ssd_col_name}3:{ssd_col_name}{data_end_row},{alt_col_name}3:{alt_col_name}{data_end_row},1,1),"N/A")'
        cell.number_format = '0.0000'
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
        
        # Significance indicator
        cell = sheet[f'{get_column_letter(start_col + 4)}{row}']
        cell.value = f'=IF(ISNUMBER({get_column_letter(start_col + 3)}{row}),IF({get_column_letter(start_col + 3)}{row}<0.05,"Yes","No"),"N/A")'
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
        
        current_row += 1
    
    return current_row + 1  # Return next available row

