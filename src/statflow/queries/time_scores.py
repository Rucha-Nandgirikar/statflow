"""Time spent calculation queries."""

def get_time_query(db1, db2):
    """Get query for time spent per graph using user_interactions."""
    return f"""
    time_scores_l1 AS (
        SELECT 
            userId,
            graphId,
            SUM(seconds_since_prev) AS total_time_spent_seconds
        FROM (
            SELECT 
                u.userId,
                u.graphId,
                u.buttonName,
                m.questionName,
                u.createdAt AS interaction_time,
                TIMESTAMPDIFF(
                    SECOND,
                    LAG(u.createdAt) OVER (PARTITION BY u.userId ORDER BY u.createdAt),
                    u.createdAt
                ) AS seconds_since_prev
            FROM {db1}.user_interactions u
            LEFT JOIN {db1}.mainstudy_responses m
              ON u.userId = m.userId
             AND u.graphId = m.graphId
             AND LEFT(u.question, 30) = LEFT(m.question, 30)
            WHERE (m.questionName IS NOT NULL OR u.buttonName = 'Begin Main Study')
        ) t
        GROUP BY userId, graphId
    ),
    time_scores_l2 AS (
        SELECT 
            userId,
            graphId,
            SUM(seconds_since_prev) AS total_time_spent_seconds
        FROM (
            SELECT 
                u.userId,
                u.graphId,
                u.buttonName,
                m.questionName,
                u.createdAt AS interaction_time,
                TIMESTAMPDIFF(
                    SECOND,
                    LAG(u.createdAt) OVER (PARTITION BY u.userId ORDER BY u.createdAt),
                    u.createdAt
                ) AS seconds_since_prev
            FROM {db2}.user_interactions u
            LEFT JOIN {db2}.mainstudy_responses m
              ON u.userId = m.userId
             AND u.graphId = m.graphId
             AND LEFT(u.question, 30) = LEFT(m.question, 30)
            WHERE (m.questionName IS NOT NULL OR u.buttonName = 'Begin Main Study')
        ) t
        GROUP BY userId, graphId
    ),
    time_pivoted_l1 AS (
        SELECT 
            CONCAT('L1_', userId) as unique_userId,
            MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END) AS EQU_1,
            MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END) AS STU_2,
            MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END) AS GOA_3,
            MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END) AS PAT_4,
            MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END) AS ENR_5,
            MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END) AS EQU_6,
            MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END) AS STU_7,
            MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END) AS GOA_8,
            MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END) AS PAT_9,
            MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END) AS ENR_10,
            -- Aggregate columns
            COALESCE(MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END), 0) AS TOTAL_TIME_SSD,
            (COALESCE(MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END), 0)) / 5 AS AVG_TIME_SSD,
            COALESCE(MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END), 0) AS TOTAL_TIME_ALT,
            (COALESCE(MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END), 0)) / 5 AS AVG_TIME_ALT,
            SUM(COALESCE(total_time_spent_seconds, 0)) AS TOTAL_OVERALL_TIME,
            AVG(COALESCE(total_time_spent_seconds, 0)) AS AVG_OVERALL_TIME
        FROM time_scores_l1
        GROUP BY userId
    ),
    time_pivoted_l2 AS (
        SELECT 
            CONCAT('L2_', userId) as unique_userId,
            MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END) AS EQU_1,
            MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END) AS STU_2,
            MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END) AS GOA_3,
            MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END) AS PAT_4,
            MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END) AS ENR_5,
            MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END) AS EQU_6,
            MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END) AS STU_7,
            MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END) AS GOA_8,
            MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END) AS PAT_9,
            MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END) AS ENR_10,
            -- Aggregate columns
            COALESCE(MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END), 0) AS TOTAL_TIME_SSD,
            (COALESCE(MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END), 0)) / 5 AS AVG_TIME_SSD,
            COALESCE(MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END), 0) AS TOTAL_TIME_ALT,
            (COALESCE(MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END), 0)) / 5 AS AVG_TIME_ALT,
            SUM(COALESCE(total_time_spent_seconds, 0)) AS TOTAL_OVERALL_TIME,
            AVG(COALESCE(total_time_spent_seconds, 0)) AS AVG_OVERALL_TIME
        FROM time_scores_l2
        GROUP BY userId
    ),
    all_time_scores AS (
        SELECT * FROM time_pivoted_l1
        UNION ALL
        SELECT * FROM time_pivoted_l2
    )
    """


def get_time_query_dynamic(databases):
    """Get query for time spent per graph - supports unlimited databases.
    
    Args:
        databases: List of database configs with 'database' and 'prefix' keys
    
    Returns:
        SQL CTE for time scores
    """
    # Build time_scores CTEs for each database
    time_score_ctEs = []
    pivoted_selects = []
    
    for idx, db in enumerate(databases):
        prefix = db['prefix'].rstrip('_')  # e.g., 'L1', 'L2', 'L3'
        db_name = db['database']
        
        time_scores_cte = f"""
    time_scores_{prefix.lower()} AS (
        SELECT 
            userId,
            graphId,
            SUM(seconds_since_prev) AS total_time_spent_seconds
        FROM (
            SELECT 
                u.userId,
                u.graphId,
                u.buttonName,
                m.questionName,
                u.createdAt AS interaction_time,
                TIMESTAMPDIFF(
                    SECOND,
                    LAG(u.createdAt) OVER (PARTITION BY u.userId ORDER BY u.createdAt),
                    u.createdAt
                ) AS seconds_since_prev
            FROM {db_name}.user_interactions u
            LEFT JOIN {db_name}.mainstudy_responses m
              ON u.userId = m.userId
             AND u.graphId = m.graphId
             AND LEFT(u.question, 30) = LEFT(m.question, 30)
            WHERE (m.questionName IS NOT NULL OR u.buttonName = 'Begin Main Study')
        ) t
        GROUP BY userId, graphId
    ),
    time_pivoted_{prefix.lower()} AS (
        SELECT 
            CONCAT('{db['prefix']}', userId) as unique_userId,
            MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END) AS EQU_1,
            MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END) AS STU_2,
            MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END) AS GOA_3,
            MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END) AS PAT_4,
            MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END) AS ENR_5,
            MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END) AS EQU_6,
            MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END) AS STU_7,
            MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END) AS GOA_8,
            MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END) AS PAT_9,
            MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END) AS ENR_10,
            COALESCE(MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END), 0) AS TOTAL_TIME_SSD,
            (COALESCE(MAX(CASE WHEN graphId = 1 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 2 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 3 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 4 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 5 THEN total_time_spent_seconds END), 0)) / 5 AS AVG_TIME_SSD,
            COALESCE(MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END), 0) +
            COALESCE(MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END), 0) AS TOTAL_TIME_ALT,
            (COALESCE(MAX(CASE WHEN graphId = 6 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 7 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 8 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 9 THEN total_time_spent_seconds END), 0) +
             COALESCE(MAX(CASE WHEN graphId = 10 THEN total_time_spent_seconds END), 0)) / 5 AS AVG_TIME_ALT,
            SUM(COALESCE(total_time_spent_seconds, 0)) AS TOTAL_OVERALL_TIME,
            AVG(COALESCE(total_time_spent_seconds, 0)) AS AVG_OVERALL_TIME
        FROM time_scores_{prefix.lower()}
        GROUP BY userId
    )"""
        
        time_score_ctEs.append(time_scores_cte)
        pivoted_selects.append(f"SELECT * FROM time_pivoted_{prefix.lower()}")
    
    # Combine all CTEs
    all_ctEs = ",\n".join(time_score_ctEs)
    all_selects = "\n        UNION ALL\n        ".join(pivoted_selects)
    
    return f"""
    {all_ctEs},
    all_time_scores AS (
        {all_selects}
    )
    """


def get_column_mapping():
    """Get display name mapping for time columns."""
    return {
        'TIME_EQU_1': 'EQU-1',
        'TIME_STU_2': 'STU-2',
        'TIME_GOA_3': 'GOA-3',
        'TIME_PAT_4': 'PAT-4',
        'TIME_ENR_5': 'ENR-5',
        'TIME_EQU_6': 'EQU-6',
        'TIME_STU_7': 'STU-7',
        'TIME_GOA_8': 'GOA-8',
        'TIME_PAT_9': 'PAT-9',
        'TIME_ENR_10': 'ENR-10',
        'TOTAL_TIME_SSD': 'Total Time SSD',
        'AVG_TIME_SSD': 'Avg Time SSD',
        'TOTAL_TIME_ALT': 'Total Time ALT',
        'AVG_TIME_ALT': 'Avg Time ALT',
        'TOTAL_OVERALL_TIME': 'Total Overall Time',
        'AVG_OVERALL_TIME': 'Avg Overall Time'
    }


def get_select_columns():
    """Get SELECT clause for time columns."""
    columns = []
    graph_types = {1: 'EQU', 2: 'STU', 3: 'GOA', 4: 'PAT', 5: 'ENR',
                  6: 'EQU', 7: 'STU', 8: 'GOA', 9: 'PAT', 10: 'ENR'}
    
    # Individual graph columns
    for graph_id in range(1, 11):
        col_name = f"TIME_{graph_types[graph_id]}_{graph_id}"
        columns.append(f"COALESCE(ts.{graph_types[graph_id]}_{graph_id}, 0) AS {col_name}")
    
    # Aggregate columns
    columns.extend([
        "COALESCE(ts.TOTAL_TIME_SSD, 0) AS TOTAL_TIME_SSD",
        "COALESCE(ts.AVG_TIME_SSD, 0) AS AVG_TIME_SSD",
        "COALESCE(ts.TOTAL_TIME_ALT, 0) AS TOTAL_TIME_ALT",
        "COALESCE(ts.AVG_TIME_ALT, 0) AS AVG_TIME_ALT",
        "COALESCE(ts.TOTAL_OVERALL_TIME, 0) AS TOTAL_OVERALL_TIME",
        "COALESCE(ts.AVG_OVERALL_TIME, 0) AS AVG_OVERALL_TIME"
    ])
    
    return columns

