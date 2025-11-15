"""Pre-study test score queries."""

def get_prestudy_query(db1, db2):
    """Get query for pre-study test scores and expertise classification.
    
    DEPRECATED: Use get_prestudy_query_dynamic() instead.
    Kept for backward compatibility.
    """
    return f"""
    prestudy_scores AS (
        SELECT 
            CONCAT('L1_', p.userId) as unique_userId,
            SUM(CASE WHEN p.isCorrect = 1 THEN 1 ELSE 0 END) AS pre_study_testscore,
            CASE 
                WHEN SUM(CASE WHEN p.isCorrect = 1 THEN 1 ELSE 0 END) >= 3 THEN 'expert'
                ELSE 'novice'
            END AS pre_test_binary
        FROM {db1}.prestudy_responses p
        WHERE p.isCorrect IS NOT NULL
        GROUP BY p.userId
        
        UNION
        
        SELECT 
            CONCAT('L2_', p.userId) as unique_userId,
            SUM(CASE WHEN p.isCorrect = 1 THEN 1 ELSE 0 END) AS pre_study_testscore,
            CASE 
                WHEN SUM(CASE WHEN p.isCorrect = 1 THEN 1 ELSE 0 END) >= 3 THEN 'expert'
                ELSE 'novice'
            END AS pre_test_binary
        FROM {db2}.prestudy_responses p
        WHERE p.isCorrect IS NOT NULL
        GROUP BY p.userId
    )
    """


def get_prestudy_query_dynamic(databases):
    """Get query for pre-study test scores - supports unlimited databases.
    
    Args:
        databases: List of database configs with 'database' and 'prefix' keys
    
    Returns:
        SQL CTE for prestudy scores
    """
    union_queries = []
    
    for db in databases:
        prefix = db['prefix']  # e.g., 'L1_', 'L2_', 'L3_'
        db_name = db['database']
        
        query = f"""
        SELECT 
            CONCAT('{prefix}', p.userId) as unique_userId,
            SUM(CASE WHEN p.isCorrect = 1 THEN 1 ELSE 0 END) AS pre_study_testscore,
            CASE 
                WHEN SUM(CASE WHEN p.isCorrect = 1 THEN 1 ELSE 0 END) >= 3 THEN 'expert'
                ELSE 'novice'
            END AS pre_test_binary
        FROM {db_name}.prestudy_responses p
        WHERE p.isCorrect IS NOT NULL
        GROUP BY p.userId"""
        
        union_queries.append(query)
    
    # Join all queries with UNION
    combined_query = "\n        UNION\n        ".join(union_queries)
    
    return f"""
    prestudy_scores AS (
        {combined_query}
    )
    """


def get_columns():
    """Get column names for pre-study scores."""
    return ['unique_userId', 'pre_study_testscore', 'pre_test_binary']


def get_column_mapping():
    """Get display name mapping for pre-study columns."""
    return {
        'unique_userId': 'Unique UserId',
        'pre_study_testscore': 'pre_study_testscore',
        'pre_test_binary': 'pre_test_binary'
    }




