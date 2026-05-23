class CleanerAgent:

    def clean(self, df):

        df = df.drop_duplicates()

        df.columns = [col.strip() for col in df.columns]

        return df