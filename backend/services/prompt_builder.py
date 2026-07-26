def build_prompt(profile, statistics):

    return f"""
You are a Senior Data Analyst.

Analyze the following dataset.

DATASET PROFILE

{profile}

STATISTICS

{statistics}

Write a professional report.

Include:

1. Executive Summary

2. Key Findings

3. Trends

4. Risks

5. Opportunities

6. Recommendations

Do NOT mention Python.

Do NOT mention code.

Write only business insights.
"""