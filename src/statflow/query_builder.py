"""Query builder that combines all category queries."""

from .queries import prestudy, time_scores, accuracy_scores, satisfaction_scores, graph_questions


class QueryBuilder:
    """Builds the complete analysis query from modular components.
    
    Supports unlimited databases configured in config.json.
    Each database should have a 'prefix' field (e.g., 'L1_', 'L2_', 'L3_', etc.)
    """
    
    def __init__(self, databases):
        """Initialize with a list of database configurations.
        
        Args:
            databases: List of database configs, each containing:
                - 'database': database name
                - 'prefix': user ID prefix (e.g., 'L1_', 'L2_', 'L3_')
                - 'host', 'port', 'user', 'password': connection details
        
        Example:
            databases = [
                {'database': 'mysql_dump', 'prefix': 'L1_', ...},
                {'database': 'mysql_dump_2', 'prefix': 'L2_', ...},
                {'database': 'mysql_dump_3', 'prefix': 'L3_', ...}
            ]
        """
        self.databases = databases
        self.db_count = len(databases)
    
    def build_query(self):
        """Build the complete SQL query for unlimited databases."""
        # Build WITH clause with all CTEs
        with_clause = "WITH user_base AS (\n"
        
        # Dynamically build UNION for all databases
        for idx, db in enumerate(self.databases):
            prefix = db['prefix'].rstrip('_')  # Remove trailing underscore for query
            db_name = db['database']
            
            if idx > 0:
                with_clause += "    UNION\n"
            
            with_clause += f"    SELECT DISTINCT userId, '{prefix}' as db_source FROM {db_name}.prestudy_responses\n"
        
        with_clause += "),\n"
        
        # Add prestudy scores (now dynamic for all databases)
        with_clause += prestudy.get_prestudy_query_dynamic(self.databases) + ",\n"
        
        # Add time scores
        with_clause += time_scores.get_time_query_dynamic(self.databases) + ",\n"
        
        # Add accuracy scores
        with_clause += accuracy_scores.get_accuracy_query_dynamic(self.databases) + ",\n"
        
        # Add satisfaction scores
        with_clause += satisfaction_scores.get_satisfaction_query_dynamic(self.databases) + ",\n"
        
        # Add graph questions
        with_clause += graph_questions.get_graph_questions_query_dynamic(self.databases) + "\n"
        
        # Build SELECT clause
        select_clause = "SELECT \n"
        select_clause += "    ps.unique_userId,\n"
        select_clause += "    ps.pre_study_testscore,\n"
        select_clause += "    ps.pre_test_binary,\n"
        
        # Add time columns
        select_clause += "    " + ",\n    ".join(time_scores.get_select_columns()) + ",\n"
        
        # Add accuracy columns
        select_clause += "    " + ",\n    ".join(accuracy_scores.get_select_columns()) + ",\n"
        
        # Add satisfaction columns
        select_clause += "    " + ",\n    ".join(satisfaction_scores.get_select_columns()) + ",\n"
        
        # Add graph question columns
        select_clause += "    " + ",\n    ".join(graph_questions.get_select_columns()) + "\n"
        
        # Build FROM and JOIN clauses
        from_clause = "FROM prestudy_scores ps\n"
        from_clause += "LEFT JOIN all_time_scores ts ON ps.unique_userId = ts.unique_userId\n"
        from_clause += "LEFT JOIN all_accuracy_scores acc ON ps.unique_userId = acc.unique_userId\n"
        from_clause += "LEFT JOIN all_satisfaction_scores sat ON ps.unique_userId = sat.unique_userId\n"
        from_clause += "LEFT JOIN all_graph_questions gq ON ps.unique_userId = gq.unique_userId\n"
        
        # Build ORDER BY clause - works for any number of databases
        # First by expert/novice, then by source database order, then by user number
        order_clause = """ORDER BY 
    CASE WHEN ps.pre_test_binary = 'expert' THEN 0 ELSE 1 END,
    FIELD(SUBSTRING_INDEX(ps.unique_userId, '_', 1), """
        
        # Add database prefixes in order
        prefixes = [f"'{db['prefix'].rstrip('_')}'" for db in self.databases]
        order_clause += ", ".join(prefixes) + "),\n"
        order_clause += "    CAST(SUBSTRING(ps.unique_userId, POSITION('_' IN ps.unique_userId) + 1) AS UNSIGNED);"
        
        # Combine all parts
        full_query = with_clause + select_clause + from_clause + order_clause
        
        return full_query
    
    def get_column_mapping(self):
        """Get complete column mapping for display names."""
        mapping = {}
        mapping.update(prestudy.get_column_mapping())
        mapping.update(time_scores.get_column_mapping())
        mapping.update(accuracy_scores.get_column_mapping())
        mapping.update(satisfaction_scores.get_column_mapping())
        mapping.update(graph_questions.get_column_mapping())
        return mapping
    
    def get_header_sections(self):
        """Get header section definitions for Excel."""
        return [
            {'name': 'User characteristics', 'start_col': 'B', 'end_col': 'C'},  # 2 cols
            {'name': 'Time', 'start_col': 'D', 'end_col': 'S'},  # 16 cols (10 individual + 6 aggregates)
            {'name': 'Accuracy', 'start_col': 'T', 'end_col': 'AI'},  # 16 cols (10 individual + 6 aggregates)
            {'name': 'Satisfaction', 'start_col': 'AJ', 'end_col': 'AY'},  # 16 cols (10 individual + 6 aggregates)
            {'name': 'Graph Questions', 'start_col': 'AZ', 'end_col': 'BK'}  # 12 cols (10 individual + 2 aggregates)
        ]

