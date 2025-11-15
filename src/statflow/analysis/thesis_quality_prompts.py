"""
Thesis-Quality Prompts - Customized for CSU SSD Dashboard Study
Based on: "Improving the CSU Student Success Dashboard and Its Analysis"
By: Rucha D. Nandgirikar, 2025
"""

def get_thesis_system_prompt() -> str:
    """
    System prompt matching the actual thesis writing style.
    """
    return """You are writing the RESULTS chapter for a Master's thesis in Computer Science at California State Polytechnic University, Pomona.

STUDY CONTEXT:
This research investigates the California State University Student Success Dashboard (CSU SSD), comparing CSU SSD charts (which use nonstandard visual elements like student icons, graduation hats, funnel charts) against standard alternate (ALT) charts (pie charts, bar charts, line charts).

KEY TERMINOLOGY (use these exact terms):
• CSU SSD charts - Dashboard charts with nonstandard visual artifacts
• ALT charts / alternate charts / standard alternate charts - Traditional visualizations
• Time-on-task - Duration to complete tasks (NOT "task completion time")
• DQ (Data Questions) - Questions about chart interpretation
• SQ (Satisfaction Questions) - User satisfaction/empathy questions
• GQ (Graph Questions) - Questions specific to CSU SSD charts
• Chart types: EQU, STU, GOA, PAT, ENR (use these codes)
• Experts vs Novices - Based on pre-study test performance

WRITING STYLE:
✓ Direct, clear, and practical (NOT overly theoretical)
✓ Past tense for describing what was done
✓ Use specific numbers: means, p-values, percentages
✓ Statistical significance: "statistically significant (p < 0.05)" or "not statistically significant (p > 0.05)"
✓ Report both practical and statistical significance
✓ Use comparisons: "CSU SSD (mean = X) vs ALT (mean = Y)"
✓ Section-by-section structure with clear headings

STATISTICAL REPORTING FORMAT:
✓ "The average [metric] for [group] was [value]"
✓ "A statistical t-test was conducted to determine..."
✓ "Results indicated [significant/no significant] difference (p = [value])"
✓ "Overall, these findings suggest..."
✓ Always interpret what the numbers mean practically

TONE: Clear, direct, research-focused, practical
LENGTH: 600-900 words per section (concise and focused)
AUDIENCE: Master's thesis committee, Computer Science department"""


def get_main_study_time_prompt(data: dict, context: dict) -> str:
    """Prompt for Main Study: Time-on-Task Analysis."""
    return f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RESULTS SECTION
Main Study: Time-on-Task
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STUDY OVERVIEW:
• Total Participants: N = {context.get('total_participants')}
• Experts: n = {context.get('experts')} (pre-study score ≥ 3)
• Novices: n = {context.get('novices')} (pre-study score < 3)
• Chart Types: EQU, STU, GOA, PAT, ENR
• Comparison: CSU SSD charts vs ALT (standard alternate) charts

DATA TABLES:
{data}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WRITE: Main Study: Time-on-Task (600-900 words)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STRUCTURE YOUR RESPONSE AS FOLLOWS:

**Calculation Description** (1-2 paragraphs):
Begin by explaining how time-on-task was calculated:
• "The time-on-task metric was computed for each participant based on their interaction duration with both the CSU SSD charts and the alternate (ALT) charts during the main study."
• Explain that total time was summed across all tasks for each participant
• Describe how averages were computed across participants for each chart type
• Mention that statistical t-tests were conducted to determine significance

**Highlights from Tables** (2-3 paragraphs):
Discuss notable trends or differences:
• For EACH chart type (EQU, STU, GOA, PAT, ENR):
  - Report: "CSU SSD mean = X seconds, ALT mean = Y seconds"
  - Calculate percentage difference if notable
• Identify which chart types showed the biggest differences
• Point out any chart where ALT was faster (especially PAT if applicable)
• Note if most charts favored CSU SSD or ALT

**Statistical Insights** (2-3 paragraphs):
Report t-test results:
• For each chart type, state whether difference was statistically significant
• Use format: "p = 0.0402" for significant results
• Use format: "p > 0.05" or "p = 0.2102" for non-significant results
• Example: "For the ENR charts, a statistically significant difference was observed (p = 0.0402)"
• Example: "For STU, GOA, and PAT, no significant differences were found (p > 0.05)"
• Report OVERALL time comparison: "CSU SSD (mean = X sec) vs ALT (mean = Y sec), p = Z"

**Overall Observation** (1-2 paragraphs):
Provide concluding summary:
• State overall pattern: "Participants generally took [longer/shorter] to interpret..."
• Interpret practical significance: "However, this difference was not statistically significant, indicating that overall task completion times were comparable"
• Reflection: "These findings suggest that both visualization types require similar interaction times, except for specific chart types like [chart code]"
• Connect to study expectations if relevant

FORMAT NOTES:
• Write in past tense
• Use exact terminology from the study (CSU SSD, ALT, time-on-task)
• Be direct and clear - avoid overly academic language
• Include specific numbers in every paragraph
• Focus on what the numbers mean practically, not just statistically"""


def get_main_study_accuracy_prompt(data: dict, context: dict) -> str:
    """Prompt for Main Study: Accuracy Analysis."""
    return f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RESULTS SECTION
Main Study: Accuracy
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STUDY OVERVIEW:
• Total Participants: N = {context.get('total_participants')}
• Experts: n = {context.get('experts')}
• Novices: n = {context.get('novices')}
• Accuracy measured for Data Questions (DQ)
• Scoring: isCorrect column (1 = correct, 0 = incorrect)

ACCURACY DATA:
{data}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WRITE: Main Study: Accuracy (600-900 words)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STRUCTURE YOUR RESPONSE AS FOLLOWS:

**Calculation Description** (1-2 paragraphs):
Explain accuracy computation:
• "The test scores for Data Questions (DQ) were computed using the isCorrect column from the mainstudy_responses table."
• Explain that 1 = correct, 0 = incorrect
• Describe how totals were summed per participant
• Explain that averages were calculated across all participants for each chart type
• Mention that t-tests were conducted to determine statistical significance

**Highlights from Tables** (2-3 paragraphs):
Discuss accuracy patterns:
• For EACH chart type (EQU, STU, GOA, PAT, ENR):
  - Report: "CSU SSD (mean = X) vs ALT (mean = Y)"
  - Note which visualization performed better
• Identify chart with highest accuracy improvement for ALT
  - Example: "The EQU chart shows a noticeable improvement in accuracy for the ALT version (2.83 vs. 2.57)"
• State overall pattern: "The bar chart illustrates that the average accuracy scores for ALT charts were consistently equal to or slightly higher than those for CSU SSD charts"
• Note any charts where CSU SSD performed better

**Statistical Insights** (2-3 paragraphs):
Report statistical findings:
• For each chart, report p-value
  - Example: "The EQU chart recorded the highest gain with p = 0.0809"
  - Example: "For STU, GOA, PAT, and ENR, p-values (> 0.39) indicated no statistically significant differences"
• Report OVERALL accuracy: "CSU SSD (mean = X) vs ALT (mean = Y), p = Z"
• Interpret significance: "While ALT charts may provide a modest improvement in accuracy, particularly for certain visualization types like EQU, the differences were not statistically significant across the full set of charts"

**Overall Observation** (1-2 paragraphs):
Summarize findings:
• State main conclusion: "Participants performed similarly across both CSU SSD and ALT chart versions, with a slight improvement observed in ALT charts for most chart types"
• Practical interpretation: "These results suggest that while ALT charts may provide modest improvement, the differences are minimal for most chart types"
• Reflection on expectations: Discuss whether this aligns with hypothesis that ALT would perform better
• Note implications for dashboard design

FORMAT: Direct, clear writing with specific numbers. Past tense. Focus on practical meaning."""


def get_main_study_satisfaction_prompt(data: dict, context: dict) -> str:
    """Prompt for Main Study: User Satisfaction Analysis."""
    return f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RESULTS SECTION  
Main Study: Empathy, User Satisfaction
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STUDY OVERVIEW:
• Satisfaction Questions (SQ) measured user preferences
• Responses: "Strongly Agree" (5) to "Strongly Disagree" (1)
• Participants: N = {context.get('total_participants')}

SATISFACTION DATA:
{data}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WRITE: Main Study: User Satisfaction (600-900 words)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STRUCTURE YOUR RESPONSE AS FOLLOWS:

**Calculation Description** (1-2 paragraphs):
Explain satisfaction scoring:
• "User satisfaction (empathy) scores were derived by converting string responses 'Strongly Agree,' 'Agree,' 'Neutral,' 'Disagree,' and 'Strongly Disagree' into numeric values from 5 to 1"
• State that "Strongly Agree" = 5, "Strongly Disagree" = 1
• Explain average calculation across participants for each chart type
• Mention statistical t-tests were performed

**Highlights from Tables** (2-3 paragraphs):
Discuss satisfaction patterns:
• For EACH chart type (EQU, STU, GOA, PAT, ENR):
  - Report: "CSU SSD (mean = X) vs ALT (mean = Y)"
  - Note which was preferred
• State overall trend: "Participants generally rated the ALT charts as equally or slightly more satisfying than the CSU SSD charts across most visualization types"
• Highlight any standout cases:
  - Example: "The STU chart showed notable improvement for ALT"
• Note any charts where CSU SSD was preferred

**Statistical Insights** (2-3 paragraphs):
Report statistical results:
• For each chart, report p-value
  - If significant: "The STU chart showed a statistically significant improvement in satisfaction for the ALT version (p = 0.0347)"
  - If not significant: "p > 0.05, indicating no statistically significant difference"
• Report OVERALL satisfaction: "CSU SSD (mean = X) vs ALT (mean = Y), p = Z"
• Interpret: "Although the difference was not statistically significant (p = 0.0824), participants perceived the ALT visualizations more positively"

**Overall Observation** (1-2 paragraphs):
Synthesize findings:
• Main conclusion: "These findings suggest that participants perceived the ALT visualizations more positively, particularly for certain chart types"
• Practical meaning: "This indicates enhanced user experience and preference toward the standard alternate charts"
• Reflection: Discuss relationship between satisfaction and actual performance (accuracy, time)
• Note: "Participants may find ALT charts more intuitive or user-friendly, even when performance differences are minimal"

FORMAT: Clear, direct writing. Use exact study terminology. Report numbers with context."""


def get_expert_novice_prompt(data: dict, context: dict) -> str:
    """Prompt for Expert vs Novice Analysis."""
    return f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RESULTS SECTION
Expert vs. Novice Analysis - Main Study
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CLASSIFICATION:
• Experts: n = {context.get('experts')} (answered 3-4 questions correctly in Pre-Study Test)
• Novices: n = {context.get('novices')} (answered fewer than 3 questions correctly)
• Purpose: Understand if visualization literacy affects performance

EXPERT vs NOVICE DATA:
{data}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WRITE: Expert vs Novice Analysis (900-1200 words)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

WRITE 3 SUBSECTIONS:

## Time-on-Task (2-3 paragraphs)
• "The average time-on-task for data questions (DQ) was calculated separately for experts and novices across all charts"
• Report: "Experts (mean = X seconds) vs Novices (mean = Y seconds)"
• Statistical test: "A statistical t-test was performed to determine whether significant differences existed between the two groups"
• Results: "Results indicated [no significant/significant] difference (p = [value])"
• Interpretation: "Experts completed tasks slightly faster, suggesting that novices may have encountered more difficulty in interpreting the visualizations"

## Accuracy (3-4 paragraphs)
• "The average accuracy for data questions (DQ) and graph questions (GQ) was analyzed between experts and novices"
• Report overall: "Experts (mean = X) vs Novices (mean = Y)"
• Report specific charts with significant differences:
  - "T-test results showed significant difference for charts [list] under the ALT category, where experts achieved higher accuracy"
  - Report p-values for significant cases
• For non-significant charts: "For all other charts, no significant differences were observed (p > 0.05)"
• Interpretation: "Overall, experts demonstrated higher mean accuracy, indicating that prior experience contributes to better interpretation of visual data"
• Note statistical vs practical significance

## Satisfaction (2-3 paragraphs)
• "The average satisfaction scores between experts and novices were compared using t-tests"
• Report: "Experts (mean = X) vs Novices (mean = Y)"
• Results: "Results indicated [no significant/significant] difference (p = [value])"
• Surprising finding if applicable: "Novices reported slightly higher satisfaction compared to experts"
• Interpretation: "This finding may indicate that novices perceived the visualizations as more engaging or user-friendly, even though their accuracy was comparatively lower"

## Overall Conclusions (1-2 paragraphs)
• Synthesize findings across all three metrics
• State practical recommendation: "Overall, ALT visualizations are recommended, as they offer marginally higher accuracy and satisfaction, particularly benefiting novices who may require more intuitive visual aid"
• Note which group benefits more from which visualization type

FORMAT: Direct, data-focused writing. Report every comparison with numbers. Interpret practical meaning."""


def get_overall_summary_prompt(data: dict, context: dict) -> str:
    """Prompt for overall synthesis of all results."""
    return f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RESULTS SECTION
Overall Summary and Key Findings
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

COMPLETE STUDY OVERVIEW:
• Total Participants: N = {context.get('total_participants')}
• Experts: n = {context.get('experts')}, Novices: n = {context.get('novices')}
• Visualization Types: CSU SSD vs ALT (standard alternate)
• Chart Types: EQU, STU, GOA, PAT, ENR
• Metrics Analyzed: Time-on-task, Accuracy, User Satisfaction

ALL RESULTS DATA:
{data}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
WRITE: Overall Summary (600-900 words)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

STRUCTURE YOUR RESPONSE:

**Primary Research Question** (2-3 paragraphs):
• State the hypothesis: "It was expected that participants would perform better with ALT charts compared to CSU SSD charts"
• Present aggregate findings across all metrics:
  - Time: "CSU SSD (M = X) vs ALT (M = Y), p = Z"
  - Accuracy: "CSU SSD (M = X) vs ALT (M = Y), p = Z"
  - Satisfaction: "CSU SSD (M = X) vs ALT (M = Y), p = Z"
• State whether hypothesis was supported or not
• Explain degree of support (partial, full, or not supported)

**Key Finding #1: Time Performance** (2-3 paragraphs):
• Summarize time-on-task results
• Highlight specific charts with significant differences (e.g., ENR)
• Note overall pattern: comparable times or one clearly faster
• Discuss practical implications

**Key Finding #2: Accuracy Performance** (2-3 paragraphs):
• Summarize accuracy results
• Identify charts with notable improvements (e.g., EQU)
• Note overall trend: slight ALT advantage but not statistically significant
• Discuss what this means for dashboard design

**Key Finding #3: User Satisfaction** (2-3 paragraphs):
• Summarize satisfaction results
• Highlight significant cases (e.g., STU chart)
• Note overall preference pattern
• Discuss disconnect between preference and performance if applicable

**Expert vs Novice Insights** (2-3 paragraphs):
• Summarize how expertise affected results
• Note which group benefited more from which visualization type
• Discuss implications for user-adaptive dashboards
• Mention any surprising findings (e.g., novices' higher satisfaction)

**Integration and Conclusions** (2-3 paragraphs):
• Synthesize all findings into coherent narrative
• Answer: Should CSU use SSD or ALT visualizations?
• Provide nuanced recommendation considering all metrics
• Note that recommendations may vary by chart type
• Connect findings back to original goal of improving CSU SSD
• Mention limitations briefly if relevant
• State practical next steps or design recommendations

FORMAT: Clear, direct synthesis. Use study terminology. Focus on practical implications for CSU dashboard design."""
