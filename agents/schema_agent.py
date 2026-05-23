class SchemaAgent:

    def detect_schema(self, df):

        schema = {}

        for col in df.columns:

            schema[col] = str(df[col].dtype)

        return schema