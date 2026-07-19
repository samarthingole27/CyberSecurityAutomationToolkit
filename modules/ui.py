import platform
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

console = Console()


def show_header():
    """Display application header"""

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    header = (
        "[bold cyan]🛡 CYBER SECURITY AUTOMATION SUITE[/bold cyan]\n"
        "[bold green]Python Automation Toolkit v1.0[/bold green]\n\n"
        f"[yellow]🖥 Operating System :[/yellow] {platform.system()}\n"
        f"[yellow]🐍 Python Version :[/yellow] {platform.python_version()}\n"
        f"[yellow]🕒 Current Time    :[/yellow] {current_time}"
    )

    console.print(
        Panel.fit(
            header,
            border_style="bright_blue",
            title="[bold white]WELCOME[/bold white]",
        )
    )


def show_menu():
    """Display main menu"""

    table = Table(
        title="[bold cyan]MAIN MENU[/bold cyan]",
        box=box.DOUBLE_EDGE,
        border_style="bright_blue",
        header_style="bold magenta",
        show_lines=True,
    )

    table.add_column("Option", justify="center", style="cyan", width=10)
    table.add_column("Module", style="green", width=45)

    table.add_row("1️⃣", "Password Strength Analyzer")
    table.add_row("2️⃣", "Hash Generator")
    table.add_row("3️⃣", "Port Scanner")
    table.add_row("4️⃣", "Log Analyzer")
    table.add_row("5️⃣", "File Integrity Monitor")
    table.add_row("6️⃣", "IP Address Validator")
    table.add_row("7️⃣", "Report Generator")
    table.add_row("0️⃣", "Exit")

    console.print(table)


def success(message):
    console.print(f"[bold green]✔ {message}[/bold green]")


def error(message):
    console.print(f"[bold red]✘ {message}[/bold red]")


def warning(message):
    console.print(f"[bold yellow]⚠ {message}[/bold yellow]")


def info(message):
    console.print(f"[bold cyan]ℹ {message}[/bold cyan]")