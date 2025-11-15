# Query Modules

This directory contains modular query components for different analysis categories.

## Structure

Each query module follows a consistent pattern:

```
category_name.py
├── get_[category]_query(db1, db2)  # Returns CTE SQL
├── get_column_mapping()             # Returns display name mapping
└── get_select_columns()             # Returns SELECT clause columns
```

## Available Modules

### 1. `prestudy.py`
- **Purpose**: Pre-study test scores and expertise classification
- **Criteria**: Users with ≥3 correct answers = "expert", <3 = "novice"
- **Output**: unique_userId, pre_study_testscore, pre_test_binary

### 2. `time_scores.py`
- **Purpose**: Time spent per graph (in seconds)
- **Source**: `user_interactions` table with LAG() window function
- **Output**: TIME_EQU_1 through TIME_ENR_10 (10 columns)

### 3. `accuracy_scores.py`
- **Purpose**: Correct DQ (Direct Question) answers per graph
- **Source**: `mainstudy_responses` where `questionName LIKE '%[TYPE]-DQ%'`
- **Output**: ACC_EQU_1 through ACC_ENR_10 (10 columns)

### 4. `satisfaction_scores.py`
- **Purpose**: Satisfaction scores from SQ2 questions
- **Scale**: Likert scale (1-5)
  - Strongly Disagree = 1
  - Disagree = 2
  - Neutral = 3
  - Agree = 4
  - Strongly Agree = 5
- **Source**: `mainstudy_responses` where `questionName LIKE '%[TYPE]-SQ2%'`
- **Output**: SAT_EQU_1 through SAT_ENR_10 (10 columns)

### 5. `graph_questions.py`
- **Purpose**: Graph-specific questions (GQ1 and GQ2) scores
- **Source**: `mainstudy_responses` where `questionName LIKE '%[TYPE]-GQ[1|2]%'`
- **Output**: GQ_EQU_1_1, GQ_EQU_1_2, ... GQ_ENR_5_2 (10 columns, graphs 1-5 only)

## Adding a New Query Module

To add a new analysis category:

### Step 1: Create the module file

Create `src/statflow/queries/your_category.py`:

```python
"""Your category description."""

def get_your_category_query(db1, db2):
    """Get query for your category."""
    return f"""
    your_category_l1 AS (
        SELECT 
            CONCAT('L1_', userId) as unique_userId,
            -- Your columns here
        FROM {db1}.your_table
        GROUP BY userId
    ),
    your_category_l2 AS (
        SELECT 
            CONCAT('L2_', userId) as unique_userId,
            -- Your columns here
        FROM {db2}.your_table
        GROUP BY userId
    ),
    all_your_category AS (
        SELECT * FROM your_category_l1
        UNION ALL
        SELECT * FROM your_category_l2
    )
    """

def get_column_mapping():
    """Get display name mapping."""
    return {
        'YOUR_COL_1': 'Display Name 1',
        'YOUR_COL_2': 'Display Name 2'
    }

def get_select_columns():
    """Get SELECT clause columns."""
    return [
        "COALESCE(yc.YOUR_COL_1, 0) AS YOUR_COL_1",
        "COALESCE(yc.YOUR_COL_2, 0) AS YOUR_COL_2"
    ]
```

### Step 2: Update query_builder.py

Add your module to `query_builder.py`:

```python
from .queries import prestudy, time_scores, ..., your_category

# In build_query():
with_clause += your_category.get_your_category_query(self.db1, self.db2) + ",\n"

# In SELECT:
select_clause += "    " + ",\n    ".join(your_category.get_select_columns()) + ",\n"

# In JOIN:
from_clause += "LEFT JOIN all_your_category yc ON ps.unique_userId = yc.unique_userId\n"

# In get_column_mapping():
mapping.update(your_category.get_column_mapping())

# In get_header_sections():
# Add your Excel header section
```

### Step 3: Test

Run `uv run python run_analysis.py` to test your changes.

## Modifying Existing Queries

To modify an existing query:

1. Open the relevant module file (e.g., `accuracy_scores.py`)
2. Edit the query logic in `get_[category]_query()`
3. Update column mappings if column names changed
4. Update `get_select_columns()` if needed
5. Test with `uv run python run_analysis.py`

## Best Practices

1. **Consistent Naming**: Use `[CATEGORY]_[TYPE]_[NUM]` format (e.g., `TIME_EQU_1`, `ACC_STU_2`)
2. **Graph Types**: EQU, STU, GOA, PAT, ENR map to graphIds 1-5 (repeating for 6-10)
3. **Database Prefixes**: Always use L1_ for mysql_dump, L2_ for mysql_dump_2
4. **COALESCE**: Use `COALESCE(..., 0)` in SELECT to handle NULL values
5. **Documentation**: Add docstrings explaining what each query does

## Query Performance

Tips for optimizing queries:

- Use indexes on `userId`, `graphId`, `questionName`
- Filter with `WHERE` before aggregating
- Use CTEs (WITH clauses) for readability and potential optimization
- Test with `EXPLAIN` to check query plans

## Troubleshooting

**Query returns no data:**
- Check table names match your database schema
- Verify `questionName LIKE` patterns match your data
- Check JOIN conditions

**Column names don't match:**
- Update `get_column_mapping()` to match actual column names
- Ensure SELECT aliases match the mapping keys

**Performance issues:**
- Add indexes to frequently filtered columns
- Consider breaking large queries into smaller CTEs
- Use `LIMIT` during testing











