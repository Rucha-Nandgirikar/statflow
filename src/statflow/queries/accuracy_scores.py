"""Accuracy (DQ test scores) queries."""

def get_accuracy_query(db1, db2):
    """Get query for accuracy scores (correct DQ answers) per graph."""
    return f"""
    accuracy_scores_l1 AS (
        SELECT 
            CONCAT('L1_', userId) as unique_userId,
            SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_EQU_1,
            SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_STU_2,
            SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_GOA_3,
            SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_PAT_4,
            SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_ENR_5,
            SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_EQU_6,
            SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_STU_7,
            SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_GOA_8,
            SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_PAT_9,
            SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_ENR_10,
            -- Aggregate columns
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END)) AS TOTAL_ACC_SSD,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END)) / 5.0 AS AVG_ACC_SSD,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END)) AS TOTAL_ACC_ALT,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END)) / 5.0 AS AVG_ACC_ALT,
            SUM(CASE WHEN isCorrect = 1 AND graphId BETWEEN 1 AND 10 AND questionName LIKE '%-DQ%' THEN 1 ELSE 0 END) AS TOTAL_OVERALL_ACC,
            SUM(CASE WHEN isCorrect = 1 AND graphId BETWEEN 1 AND 10 AND questionName LIKE '%-DQ%' THEN 1 ELSE 0 END) / 10.0 AS AVG_OVERALL_ACC
        FROM {db1}.mainstudy_responses
        WHERE isCorrect IS NOT NULL
        GROUP BY userId
    ),
    accuracy_scores_l2 AS (
        SELECT 
            CONCAT('L2_', userId) as unique_userId,
            SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_EQU_1,
            SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_STU_2,
            SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_GOA_3,
            SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_PAT_4,
            SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_ENR_5,
            SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_EQU_6,
            SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_STU_7,
            SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_GOA_8,
            SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_PAT_9,
            SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_ENR_10,
            -- Aggregate columns
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END)) AS TOTAL_ACC_SSD,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END)) / 5.0 AS AVG_ACC_SSD,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END)) AS TOTAL_ACC_ALT,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END)) / 5.0 AS AVG_ACC_ALT,
            SUM(CASE WHEN isCorrect = 1 AND graphId BETWEEN 1 AND 10 AND questionName LIKE '%-DQ%' THEN 1 ELSE 0 END) AS TOTAL_OVERALL_ACC,
            SUM(CASE WHEN isCorrect = 1 AND graphId BETWEEN 1 AND 10 AND questionName LIKE '%-DQ%' THEN 1 ELSE 0 END) / 10.0 AS AVG_OVERALL_ACC
        FROM {db2}.mainstudy_responses
        WHERE isCorrect IS NOT NULL
        GROUP BY userId
    ),
    all_accuracy_scores AS (
        SELECT * FROM accuracy_scores_l1
        UNION ALL
        SELECT * FROM accuracy_scores_l2
    )
    """


def get_accuracy_query_dynamic(databases):
    """Get query for accuracy scores - supports unlimited databases.
    
    Args:
        databases: List of database configs with 'database' and 'prefix' keys
    
    Returns:
        SQL CTE for accuracy scores
    """
    accuracy_ctEs = []
    accuracy_selects = []
    
    for db in databases:
        prefix = db['prefix'].rstrip('_')  # e.g., 'L1', 'L2', 'L3'
        db_name = db['database']
        prefix_full = db['prefix']  # With trailing underscore
        
        acc_cte = f"""
    accuracy_scores_{prefix.lower()} AS (
        SELECT 
            CONCAT('{prefix_full}', userId) as unique_userId,
            SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_EQU_1,
            SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_STU_2,
            SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_GOA_3,
            SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_PAT_4,
            SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_ENR_5,
            SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_EQU_6,
            SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_STU_7,
            SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_GOA_8,
            SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_PAT_9,
            SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END) AS ACC_ENR_10,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END)) AS TOTAL_ACC_SSD,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 1 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 2 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 3 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 4 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 5 AND isCorrect = 1 THEN 1 ELSE 0 END)) / 5.0 AS AVG_ACC_SSD,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END)) AS TOTAL_ACC_ALT,
            (SUM(CASE WHEN questionName LIKE '%EQU-DQ%' AND graphId = 6 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%STU-DQ%' AND graphId = 7 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%GOA-DQ%' AND graphId = 8 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%PAT-DQ%' AND graphId = 9 AND isCorrect = 1 THEN 1 ELSE 0 END) +
             SUM(CASE WHEN questionName LIKE '%ENR-DQ%' AND graphId = 10 AND isCorrect = 1 THEN 1 ELSE 0 END)) / 5.0 AS AVG_ACC_ALT,
            SUM(CASE WHEN isCorrect = 1 AND graphId BETWEEN 1 AND 10 AND questionName LIKE '%-DQ%' THEN 1 ELSE 0 END) AS TOTAL_OVERALL_ACC,
            SUM(CASE WHEN isCorrect = 1 AND graphId BETWEEN 1 AND 10 AND questionName LIKE '%-DQ%' THEN 1 ELSE 0 END) / 10.0 AS AVG_OVERALL_ACC
        FROM {db_name}.mainstudy_responses
        WHERE isCorrect IS NOT NULL
        GROUP BY userId
    )"""
        
        accuracy_ctEs.append(acc_cte)
        accuracy_selects.append(f"SELECT * FROM accuracy_scores_{prefix.lower()}")
    
    all_ctEs = ",\n".join(accuracy_ctEs)
    all_selects = "\n        UNION ALL\n        ".join(accuracy_selects)
    
    return f"""
    {all_ctEs},
    all_accuracy_scores AS (
        {all_selects}
    )
    """


def get_column_mapping():
    """Get display name mapping for accuracy columns."""
    return {
        'ACC_EQU_1': 'EQU-1',
        'ACC_STU_2': 'STU-2',
        'ACC_GOA_3': 'GOA-3',
        'ACC_PAT_4': 'PAT-4',
        'ACC_ENR_5': 'ENR-5',
        'ACC_EQU_6': 'EQU-6',
        'ACC_STU_7': 'STU-7',
        'ACC_GOA_8': 'GOA-8',
        'ACC_PAT_9': 'PAT-9',
        'ACC_ENR_10': 'ENR-10',
        'TOTAL_ACC_SSD': 'Total Acc SSD',
        'AVG_ACC_SSD': 'Avg Acc SSD',
        'TOTAL_ACC_ALT': 'Total Acc ALT',
        'AVG_ACC_ALT': 'Avg Acc ALT',
        'TOTAL_OVERALL_ACC': 'Total Overall Acc',
        'AVG_OVERALL_ACC': 'Avg Overall Acc'
    }


def get_select_columns():
    """Get SELECT clause for accuracy columns."""
    columns = []
    graph_types = {1: 'EQU', 2: 'STU', 3: 'GOA', 4: 'PAT', 5: 'ENR',
                  6: 'EQU', 7: 'STU', 8: 'GOA', 9: 'PAT', 10: 'ENR'}
    
    # Individual graph columns
    for graph_id in range(1, 11):
        col_name = f"ACC_{graph_types[graph_id]}_{graph_id}"
        columns.append(f"COALESCE(acc.{col_name}, 0) AS {col_name}")
    
    # Aggregate columns
    columns.extend([
        "COALESCE(acc.TOTAL_ACC_SSD, 0) AS TOTAL_ACC_SSD",
        "COALESCE(acc.AVG_ACC_SSD, 0) AS AVG_ACC_SSD",
        "COALESCE(acc.TOTAL_ACC_ALT, 0) AS TOTAL_ACC_ALT",
        "COALESCE(acc.AVG_ACC_ALT, 0) AS AVG_ACC_ALT",
        "COALESCE(acc.TOTAL_OVERALL_ACC, 0) AS TOTAL_OVERALL_ACC",
        "COALESCE(acc.AVG_OVERALL_ACC, 0) AS AVG_OVERALL_ACC"
    ])
    
    return columns

