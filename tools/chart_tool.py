import plotly.express as px
import os

def generate_visualizations(df):

    charts = []

    numeric_cols = df.select_dtypes(include=['number']).columns
    categorical_cols = df.select_dtypes(include=['object']).columns

    os.makedirs("charts", exist_ok=True)

    # BEAUTIFUL COLOR THEMES
    color_palettes = [
        px.colors.qualitative.Bold,
        px.colors.qualitative.Pastel,
        px.colors.qualitative.Vivid,
        px.colors.qualitative.Dark24,
        px.colors.qualitative.Set3
    ]

    palette_index = 0

    # HISTOGRAMS
    if len(numeric_cols) > 0:

        for col in numeric_cols:

            colors = color_palettes[
                palette_index % len(color_palettes)
            ]

            fig = px.histogram(
                df,
                x=col,
                title=f"{col} Distribution",
                color_discrete_sequence=colors
            )

            fig.update_layout(
                template="plotly_dark",
                title_font_size=24,
                title_x=0.5
            )

            path = f"charts/{col}_histogram.html"

            fig.write_html(path)

            charts.append(path)

            palette_index += 1

    # BAR CHART
    if len(categorical_cols) > 0 and len(numeric_cols) > 0:

        colors = color_palettes[
            palette_index % len(color_palettes)
        ]

        fig = px.bar(
            df,
            x=categorical_cols[0],
            y=numeric_cols[0],
            color=categorical_cols[0],
            title=f"{categorical_cols[0]} vs {numeric_cols[0]}",
            color_discrete_sequence=colors
        )

        fig.update_layout(
            template="plotly_dark",
            title_font_size=24,
            title_x=0.5
        )

        path = "charts/bar_chart.html"

        fig.write_html(path)

        charts.append(path)

        palette_index += 1

    # PIE CHART
    if len(categorical_cols) > 0 and len(numeric_cols) > 0:

        colors = color_palettes[
            palette_index % len(color_palettes)
        ]

        pie = px.pie(
            df,
            names=categorical_cols[0],
            values=numeric_cols[0],
            title=f"{numeric_cols[0]} Share by {categorical_cols[0]}",
            color_discrete_sequence=colors
        )

        pie.update_layout(
            template="plotly_dark",
            title_font_size=24,
            title_x=0.5
        )

        path = "charts/pie_chart.html"

        pie.write_html(path)

        charts.append(path)

        palette_index += 1

    # LINE CHART
    if len(numeric_cols) >= 2:

        colors = color_palettes[
            palette_index % len(color_palettes)
        ]

        line = px.line(
            df,
            x=numeric_cols[0],
            y=numeric_cols[1],
            title=f"{numeric_cols[0]} vs {numeric_cols[1]} Trend",
            color_discrete_sequence=colors
        )

        line.update_layout(
            template="plotly_dark",
            title_font_size=24,
            title_x=0.5
        )

        path = "charts/line_chart.html"

        line.write_html(path)

        charts.append(path)

        palette_index += 1

    return charts