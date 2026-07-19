import os
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def log_analyzer():

    console.print(
        Panel.fit(
            "[bold cyan]Log Analyzer[/bold cyan]",
            border_style="blue"
        )
    )

    log_path = input("\nEnter full log file path: ").strip().replace('"', "")

    if not os.path.exists(log_path):
        console.print("[bold red]Log file not found![/bold red]")
        input("\nPress Enter to continue...")
        return

    info_count = 0
    warning_count = 0
    error_count = 0
    total_logs = 0

    try:

        with open(log_path, "r", encoding="utf-8") as file:

            for line in file:

                total_logs += 1

                upper_line = line.upper()

                if "INFO" in upper_line:
                    info_count += 1

                elif "WARNING" in upper_line:
                    warning_count += 1

                elif "ERROR" in upper_line:
                    error_count += 1

        table = Table(title="Log Analysis Report")

        table.add_column("Log Level", style="cyan", justify="center")
        table.add_column("Count", style="green", justify="center")

        table.add_row("INFO", str(info_count))
        table.add_row("WARNING", str(warning_count))
        table.add_row("ERROR", str(error_count))
        table.add_row("TOTAL", str(total_logs))

        console.print(table)

        os.makedirs("reports", exist_ok=True)

        report_name = f"reports/log_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        with open(report_name, "w", encoding="utf-8") as report:

            report.write("===== LOG ANALYSIS REPORT =====\n\n")
            report.write(f"Log File : {log_path}\n")
            report.write(f"Analysis Time : {datetime.now()}\n\n")

            report.write(f"INFO : {info_count}\n")
            report.write(f"WARNING : {warning_count}\n")
            report.write(f"ERROR : {error_count}\n")
            report.write(f"TOTAL : {total_logs}\n")

        console.print(f"\n[bold green]Report Saved:[/bold green] {report_name}")

    except Exception as e:

        console.print(f"[bold red]Error:[/bold red] {e}")

    input("\nPress Enter to return to Main Menu...")