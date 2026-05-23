class ReportAgent:

    def generate_report(self, summary, schema, issues):

        report = f"""
# AI DATA ANALYSIS REPORT

## Dataset Schema
{schema}

## Validation Issues
{issues}

## AI Insights
{summary}
"""

        return report