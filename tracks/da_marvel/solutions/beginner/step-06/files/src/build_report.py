"""Build output/report.html: KPIs, box office by phase, top films, characters."""

from pathlib import Path

import duckdb
import plotly.express as px
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent.parent


def connect() -> duckdb.DuckDBPyConnection:
    """In-memory DuckDB with one view per raw CSV, then the cleaned views from sql/views/."""
    con = duckdb.connect()
    con.execute(f"CREATE VIEW characters AS SELECT * FROM read_csv_auto('{(ROOT / 'data/raw/marvel_characters.csv').as_posix()}')")
    con.execute(f"CREATE VIEW films AS SELECT * FROM read_csv_auto('{(ROOT / 'data/raw/mcu_films.csv').as_posix()}')")
    for view_file in sorted((ROOT / "sql" / "views").glob("*.sql")):
        con.execute(view_file.read_text(encoding="utf-8"))
    return con


def run_sql(con: duckdb.DuckDBPyConnection, name: str):
    """Run a query from sql/ and return a DataFrame."""
    return con.execute((ROOT / "sql" / name).read_text(encoding="utf-8")).df()


def format_dollars(amount: float) -> str:
    """$2.8B / $415.1M."""
    return f"${amount / 1e9:.1f}B" if amount >= 1e9 else f"${amount / 1e6:.1f}M"


def main() -> None:
    """Run the queries and render the report."""
    con = connect()
    kpis = run_sql(con, "01_kpis.sql").iloc[0]
    by_phase = run_sql(con, "02_box_office_by_phase.sql")
    top_films = run_sql(con, "03_top_films.sql")
    by_status = run_sql(con, "04_characters_by_status.sql")

    phase_chart = px.bar(by_phase, x="phase", y="box_office", text="film_count",
                         title="Worldwide box office by MCU phase (USD)")
    status_chart = px.bar(by_status.head(12), x="alignment", y="character_count", color="status",
                          barmode="group", title="Characters by alignment and status")
    sections = [
        {"title": "Box office by phase", "html": phase_chart.to_html(full_html=False, include_plotlyjs="inline")},
        {"title": "Top 10 films", "html": top_films.assign(box_office=top_films["box_office"].map(format_dollars))
            .to_html(index=False)},
        {"title": "Characters", "html": status_chart.to_html(full_html=False, include_plotlyjs=False)},
    ]
    kpi_cards = [
        {"label": "Worldwide box office", "value": format_dollars(kpis["total_box_office"])},
        {"label": "MCU films", "value": int(kpis["film_count"])},
        {"label": "Marvel characters", "value": f"{int(kpis['character_count']):,}"},
        {"label": "Characters alive", "value": f"{kpis['alive_share']:.0%}"},
    ]

    env = Environment(loader=FileSystemLoader(ROOT / "templates"))
    html = env.get_template("report.html.j2").render(title="MCU Report", kpis=kpi_cards, sections=sections)
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    (output / "report.html").write_text(html, encoding="utf-8")
    print(f"Report written to {output / 'report.html'}")


if __name__ == "__main__":
    main()
