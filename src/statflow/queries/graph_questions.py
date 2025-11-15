"""Graph Questions (GQ1/GQ2) score queries."""

def get_graph_questions_query(db1, db2):
    """Get query for graph questions (GQ1 and GQ2) scores for graphs 1-5."""
    return f"""
    graph_questions_l1 AS (
        SELECT 
            CONCAT('L1_', userId) as unique_userId,
            SUM(CASE WHEN questionName LIKE '%EQU-GQ1%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_EQU_1_1,
            SUM(CASE WHEN questionName LIKE '%EQU-GQ2%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_EQU_1_2,
            SUM(CASE WHEN questionName LIKE '%STU-GQ1%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_STU_2_1,
            SUM(CASE WHEN questionName LIKE '%STU-GQ2%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_STU_2_2,
            SUM(CASE WHEN questionName LIKE '%GOA-GQ1%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_GOA_3_1,
            SUM(CASE WHEN questionName LIKE '%GOA-GQ2%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_GOA_3_2,
            SUM(CASE WHEN questionName LIKE '%PAT-GQ1%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_PAT_4_1,
            SUM(CASE WHEN questionName LIKE '%PAT-GQ2%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_PAT_4_2,
            SUM(CASE WHEN questionName LIKE '%ENR-GQ1%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_ENR_5_1,
            SUM(CASE WHEN questionName LIKE '%ENR-GQ2%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_ENR_5_2,
            -- Aggregate columns
            SUM(CASE WHEN questionName LIKE '%-GQ%' AND graphId BETWEEN 1 AND 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS TOTAL_GQ_SCORE,
            SUM(CASE WHEN questionName LIKE '%-GQ%' AND graphId BETWEEN 1 AND 5 AND isCorrect = 1 THEN 1 ELSE 0 END) / 10.0 AS AVG_GQ_SCORE
        FROM {db1}.mainstudy_responses
        WHERE isCorrect IS NOT NULL
        GROUP BY userId
    ),
    graph_questions_l2 AS (
        SELECT 
            CONCAT('L2_', userId) as unique_userId,
            SUM(CASE WHEN questionName LIKE '%EQU-GQ1%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_EQU_1_1,
            SUM(CASE WHEN questionName LIKE '%EQU-GQ2%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_EQU_1_2,
            SUM(CASE WHEN questionName LIKE '%STU-GQ1%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_STU_2_1,
            SUM(CASE WHEN questionName LIKE '%STU-GQ2%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_STU_2_2,
            SUM(CASE WHEN questionName LIKE '%GOA-GQ1%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_GOA_3_1,
            SUM(CASE WHEN questionName LIKE '%GOA-GQ2%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_GOA_3_2,
            SUM(CASE WHEN questionName LIKE '%PAT-GQ1%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_PAT_4_1,
            SUM(CASE WHEN questionName LIKE '%PAT-GQ2%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_PAT_4_2,
            SUM(CASE WHEN questionName LIKE '%ENR-GQ1%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_ENR_5_1,
            SUM(CASE WHEN questionName LIKE '%ENR-GQ2%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_ENR_5_2,
            -- Aggregate columns
            SUM(CASE WHEN questionName LIKE '%-GQ%' AND graphId BETWEEN 1 AND 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS TOTAL_GQ_SCORE,
            SUM(CASE WHEN questionName LIKE '%-GQ%' AND graphId BETWEEN 1 AND 5 AND isCorrect = 1 THEN 1 ELSE 0 END) / 10.0 AS AVG_GQ_SCORE
        FROM {db2}.mainstudy_responses
        WHERE isCorrect IS NOT NULL
        GROUP BY userId
    ),
    all_graph_questions AS (
        SELECT * FROM graph_questions_l1
        UNION ALL
        SELECT * FROM graph_questions_l2
    )
    """


def get_graph_questions_query_dynamic(databases):
    """Get query for graph questions - supports unlimited databases.
    
    Args:
        databases: List of database configs with 'database' and 'prefix' keys
    
    Returns:
        SQL CTE for graph questions
    """
    gq_ctEs = []
    gq_selects = []
    
    for db in databases:
        prefix = db['prefix'].rstrip('_')  # e.g., 'L1', 'L2', 'L3'
        db_name = db['database']
        prefix_full = db['prefix']  # With trailing underscore
        
        gq_cte = f"""
    graph_questions_{prefix.lower()} AS (
        SELECT 
            CONCAT('{prefix_full}', userId) as unique_userId,
            SUM(CASE WHEN questionName LIKE '%EQU-GQ1%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_EQU_1_1,
            SUM(CASE WHEN questionName LIKE '%EQU-GQ2%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_EQU_1_2,
            SUM(CASE WHEN questionName LIKE '%STU-GQ1%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_STU_2_1,
            SUM(CASE WHEN questionName LIKE '%STU-GQ2%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_STU_2_2,
            SUM(CASE WHEN questionName LIKE '%GOA-GQ1%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_GOA_3_1,
            SUM(CASE WHEN questionName LIKE '%GOA-GQ2%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_GOA_3_2,
            SUM(CASE WHEN questionName LIKE '%PAT-GQ1%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_PAT_4_1,
            SUM(CASE WHEN questionName LIKE '%PAT-GQ2%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_PAT_4_2,
            SUM(CASE WHEN questionName LIKE '%ENR-GQ1%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_ENR_5_1,
            SUM(CASE WHEN questionName LIKE '%ENR-GQ2%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS GQ_ENR_5_2,
            SUM(CASE WHEN questionName LIKE '%-GQ%' AND graphId BETWEEN 1 AND 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS TOTAL_GQ_SCORE,
            SUM(CASE WHEN questionName LIKE '%-GQ%' AND graphId BETWEEN 1 AND 5 AND isCorrect = 1 THEN 1 ELSE 0 END) / 10.0 AS AVG_GQ_SCORE
        FROM {db_name}.mainstudy_responses
        WHERE isCorrect IS NOT NULL
        GROUP BY userId
    )"""
        
        gq_ctEs.append(gq_cte)
        gq_selects.append(f"SELECT * FROM graph_questions_{prefix.lower()}")
    
    all_ctEs = ",\n".join(gq_ctEs)
    all_selects = "\n        UNION ALL\n        ".join(gq_selects)
    
    return f"""
    {all_ctEs},
    all_graph_questions AS (
        {all_selects}
    )
    """


def get_column_mapping():
    """Get display name mapping for graph question columns."""
    return {
        'GQ_EQU_1_1': 'EQU-1-1',
        'GQ_EQU_1_2': 'EQU-1-2',
        'GQ_STU_2_1': 'STU-2-1',
        'GQ_STU_2_2': 'STU-2-2',
        'GQ_GOA_3_1': 'GOA-3-1',
        'GQ_GOA_3_2': 'GOA-3-2',
        'GQ_PAT_4_1': 'PAT-4-1',
        'GQ_PAT_4_2': 'PAT-4-2',
        'GQ_ENR_5_1': 'ENR-5-1',
        'GQ_ENR_5_2': 'ENR-5-2',
        'TOTAL_GQ_SCORE': 'Total GQ Score',
        'AVG_GQ_SCORE': 'Avg GQ Score'
    }


def get_select_columns():
    """Get SELECT clause for graph question columns."""
    columns = []
    graph_types = {1: 'EQU', 2: 'STU', 3: 'GOA', 4: 'PAT', 5: 'ENR'}
    
    # Individual graph question columns
    for graph_id in range(1, 6):
        for gq_num in [1, 2]:
            col_name = f"GQ_{graph_types[graph_id]}_{graph_id}_{gq_num}"
            columns.append(f"COALESCE(gq.{col_name}, 0) AS {col_name}")
    
    # Aggregate columns
    columns.extend([
        "COALESCE(gq.TOTAL_GQ_SCORE, 0) AS TOTAL_GQ_SCORE",
        "COALESCE(gq.AVG_GQ_SCORE, 0) AS AVG_GQ_SCORE"
    ])
    
    return columns

