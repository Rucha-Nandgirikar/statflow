"""Satisfaction score queries (Likert scale)."""

def get_satisfaction_case_statement():
    """Get the CASE statement for converting Likert scale answers to numbers."""
    return """CASE userAnswer
                WHEN 'Strongly Disagree' THEN 1
                WHEN 'Disagree' THEN 2
                WHEN 'Neutral' THEN 3
                WHEN 'Agree' THEN 4
                WHEN 'Strongly Agree' THEN 5
            END"""


def get_satisfaction_query(db1, db2):
    """Get query for satisfaction scores (SQ2 Likert scale) per graph."""
    case_stmt = get_satisfaction_case_statement()
    
    return f"""
    satisfaction_scores_l1 AS (
        SELECT 
            CONCAT('L1_', userId) as unique_userId,
            MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END) AS SAT_EQU_1,
            MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END) AS SAT_STU_2,
            MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END) AS SAT_GOA_3,
            MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END) AS SAT_PAT_4,
            MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END) AS SAT_ENR_5,
            MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END) AS SAT_EQU_6,
            MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END) AS SAT_STU_7,
            MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END) AS SAT_GOA_8,
            MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END) AS SAT_PAT_9,
            MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END) AS SAT_ENR_10,
            -- Aggregate columns
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0)) AS TOTAL_SAT_SSD,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0)) / 5.0 AS AVG_SAT_SSD,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) AS TOTAL_SAT_ALT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) / 5.0 AS AVG_SAT_ALT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) AS TOTAL_OVERALL_SAT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) / 10.0 AS AVG_OVERALL_SAT
        FROM {db1}.mainstudy_responses
        WHERE userAnswer IN ('Strongly Disagree','Disagree','Neutral','Agree','Strongly Agree')
          AND questionName LIKE '%-SQ2%'
        GROUP BY userId
    ),
    satisfaction_scores_l2 AS (
        SELECT 
            CONCAT('L2_', userId) as unique_userId,
            MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END) AS SAT_EQU_1,
            MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END) AS SAT_STU_2,
            MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END) AS SAT_GOA_3,
            MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END) AS SAT_PAT_4,
            MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END) AS SAT_ENR_5,
            MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END) AS SAT_EQU_6,
            MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END) AS SAT_STU_7,
            MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END) AS SAT_GOA_8,
            MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END) AS SAT_PAT_9,
            MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END) AS SAT_ENR_10,
            -- Aggregate columns
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0)) AS TOTAL_SAT_SSD,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0)) / 5.0 AS AVG_SAT_SSD,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) AS TOTAL_SAT_ALT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) / 5.0 AS AVG_SAT_ALT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) AS TOTAL_OVERALL_SAT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) / 10.0 AS AVG_OVERALL_SAT
        FROM {db2}.mainstudy_responses
        WHERE userAnswer IN ('Strongly Disagree','Disagree','Neutral','Agree','Strongly Agree')
          AND questionName LIKE '%-SQ2%'
        GROUP BY userId
    ),
    all_satisfaction_scores AS (
        SELECT * FROM satisfaction_scores_l1
        UNION ALL
        SELECT * FROM satisfaction_scores_l2
    )
    """


def get_satisfaction_query_dynamic(databases):
    """Get query for satisfaction scores - supports unlimited databases.
    
    Args:
        databases: List of database configs with 'database' and 'prefix' keys
    
    Returns:
        SQL CTE for satisfaction scores
    """
    case_stmt = get_satisfaction_case_statement()
    satisfaction_ctEs = []
    satisfaction_selects = []
    
    for db in databases:
        prefix = db['prefix'].rstrip('_')  # e.g., 'L1', 'L2', 'L3'
        db_name = db['database']
        prefix_full = db['prefix']  # With trailing underscore
        
        sat_cte = f"""
    satisfaction_scores_{prefix.lower()} AS (
        SELECT 
            CONCAT('{prefix_full}', userId) as unique_userId,
            MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END) AS SAT_EQU_1,
            MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END) AS SAT_STU_2,
            MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END) AS SAT_GOA_3,
            MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END) AS SAT_PAT_4,
            MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END) AS SAT_ENR_5,
            MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END) AS SAT_EQU_6,
            MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END) AS SAT_STU_7,
            MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END) AS SAT_GOA_8,
            MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END) AS SAT_PAT_9,
            MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END) AS SAT_ENR_10,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0)) AS TOTAL_SAT_SSD,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0)) / 5.0 AS AVG_SAT_SSD,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) AS TOTAL_SAT_ALT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) / 5.0 AS AVG_SAT_ALT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) AS TOTAL_OVERALL_SAT,
            (COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 1 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 2 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 3 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 4 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 5 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%EQU-SQ2%' AND graphId = 6 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%STU-SQ2%' AND graphId = 7 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%GOA-SQ2%' AND graphId = 8 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%PAT-SQ2%' AND graphId = 9 THEN {case_stmt} END), 0) +
             COALESCE(MAX(CASE WHEN questionName LIKE '%ENR-SQ2%' AND graphId = 10 THEN {case_stmt} END), 0)) / 10.0 AS AVG_OVERALL_SAT
        FROM {db_name}.mainstudy_responses
        WHERE userAnswer IN ('Strongly Disagree','Disagree','Neutral','Agree','Strongly Agree')
          AND questionName LIKE '%-SQ2%'
        GROUP BY userId
    )"""
        
        satisfaction_ctEs.append(sat_cte)
        satisfaction_selects.append(f"SELECT * FROM satisfaction_scores_{prefix.lower()}")
    
    all_ctEs = ",\n".join(satisfaction_ctEs)
    all_selects = "\n        UNION ALL\n        ".join(satisfaction_selects)
    
    return f"""
    {all_ctEs},
    all_satisfaction_scores AS (
        {all_selects}
    )
    """


def get_column_mapping():
    """Get display name mapping for satisfaction columns."""
    return {
        'SAT_EQU_1': 'EQU-1',
        'SAT_STU_2': 'STU-2',
        'SAT_GOA_3': 'GOA-3',
        'SAT_PAT_4': 'PAT-4',
        'SAT_ENR_5': 'ENR-5',
        'SAT_EQU_6': 'EQU-6',
        'SAT_STU_7': 'STU-7',
        'SAT_GOA_8': 'GOA-8',
        'SAT_PAT_9': 'PAT-9',
        'SAT_ENR_10': 'ENR-10',
        'TOTAL_SAT_SSD': 'Total Sat SSD',
        'AVG_SAT_SSD': 'Avg Sat SSD',
        'TOTAL_SAT_ALT': 'Total Sat ALT',
        'AVG_SAT_ALT': 'Avg Sat ALT',
        'TOTAL_OVERALL_SAT': 'Total Overall Sat',
        'AVG_OVERALL_SAT': 'Avg Overall Sat'
    }


def get_select_columns():
    """Get SELECT clause for satisfaction columns."""
    columns = []
    graph_types = {1: 'EQU', 2: 'STU', 3: 'GOA', 4: 'PAT', 5: 'ENR',
                  6: 'EQU', 7: 'STU', 8: 'GOA', 9: 'PAT', 10: 'ENR'}
    
    # Individual graph columns
    for graph_id in range(1, 11):
        col_name = f"SAT_{graph_types[graph_id]}_{graph_id}"
        columns.append(f"COALESCE(sat.{col_name}, 0) AS {col_name}")
    
    # Aggregate columns
    columns.extend([
        "COALESCE(sat.TOTAL_SAT_SSD, 0) AS TOTAL_SAT_SSD",
        "COALESCE(sat.AVG_SAT_SSD, 0) AS AVG_SAT_SSD",
        "COALESCE(sat.TOTAL_SAT_ALT, 0) AS TOTAL_SAT_ALT",
        "COALESCE(sat.AVG_SAT_ALT, 0) AS AVG_SAT_ALT",
        "COALESCE(sat.TOTAL_OVERALL_SAT, 0) AS TOTAL_OVERALL_SAT",
        "COALESCE(sat.AVG_OVERALL_SAT, 0) AS AVG_OVERALL_SAT"
    ])
    
    return columns

