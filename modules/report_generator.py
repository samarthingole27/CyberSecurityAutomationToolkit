import os
from datetime import datetime

from rich.console import Console
from rich.panel import Panel

console = Console()


def report_generator():

    console.print(
        Panel.fit(
            "[bold cyan]Report Generator[/bold cyan]",
            border_style="blue"
        )
    )

    os.makedirs("reports", exist_ok=True)

    report_name = f"reports/toolkit_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    with open(report_name, "w", encoding="utf-8") as report:

        report.write("=" * 60 + "\n")
        report.write("CYBER SECURITY AUTOMATION SUITE REPORT\n")
        report.write("=" * 60 + "\n\n")

        report.write(f"Generated On : {datetime.now()}\n\n")

        report.write("Modules Included\n")
        report.write("------------------------------\n")
        report.write("✔ Password Strength Analyzer\n")
        report.write("✔ Hash Generator\n")
        report.write("✔ Port Scanner\n")
        report.write("✔ File Integrity Monitor\n")
        report.write("✔ Log Analyzer\n")
        report.write("✔ IP Address Validator\n\n")

        report.write("Project Developed By\n")
        report.write("------------------------------\n")
        report.write("Samarth Ingole\n")

    console.print(f"\n[bold green]Report Generated Successfully![/bold green]")
    console.print(f"[bold cyan]Saved To:[/bold cyan] {report_name}")

    input("\nPress Enter to return to Main Menu...")