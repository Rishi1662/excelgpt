from tools.excel_tool import load_excel
from tools.validation_tool import validate_dataframe

from agents.cleaner_agent import CleanerAgent
from agents.schema_agent import SchemaAgent
from agents.visualization_agent import VisualizationAgent
from agents.insight_agent import InsightAgent
from agents.report_agent import ReportAgent


class OrchestratorAgent:

    def __init__(self):

        self.cleaner = CleanerAgent()

        self.schema_agent = SchemaAgent()

        self.visualizer = VisualizationAgent()

        self.insight_agent = InsightAgent()

        self.report_agent = ReportAgent()


    def execute(self, file_path):

        df = load_excel(file_path)

        shape = df.shape

        issues = validate_dataframe(df)

        cleaned_df = self.cleaner.clean(df)

        schema = self.schema_agent.detect_schema(cleaned_df)

        charts = self.visualizer.create_charts(cleaned_df)

        insights = self.insight_agent.analyze(cleaned_df)

        report = self.report_agent.generate_report(
            insights,
            schema,
            issues
        )

        return {
            "shape": shape,
            "schema": schema,
            "issues": issues,
            "charts": charts,
            "insights": insights,
            "report": report
        }