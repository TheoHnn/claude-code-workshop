"""Build output/report.html."""

from pathlib import Path

import duckdb
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent.parent


def connect():
    con = duckdb.connect()
    con.execute(f"CREATE VIEW characters AS SELECT * FROM read_csv_auto('{(ROOT / 'data/raw/marvel_characters.csv').as_posix()}')")
    con.execute(f"CREATE VIEW films AS SELECT * FROM read_csv_auto('{(ROOT / 'data/raw/mcu_films.csv').as_posix()}')")
    return con


def run_sql(con, name):
    return con.execute((ROOT / "sql" / name).read_text(encoding="utf-8")).df()


def main():
    con = connect()
    example = run_sql(con, "00_example.sql")

    # TODO: KPIs, charts, sections

    env = Environment(loader=FileSystemLoader(ROOT / "templates"))
    html = env.get_template("report.html.j2").render(
        title="MCU Report",
        kpis=[],
        sections=[{"title": "Characters by alignment", "html": example.to_html(index=False)}],
    )
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    (output / "report.html").write_text(html, encoding="utf-8")
    print(f"Report written to {output / 'report.html'}")


if __name__ == "__main__":
    main()
