import ipaddress

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def ip_validator():

    console.print(
        Panel.fit(
            "[bold cyan]IP Address Validator[/bold cyan]",
            border_style="blue"
        )
    )

    ip = input("\nEnter IP Address: ").strip()

    try:

        ip_obj = ipaddress.ip_address(ip)

        table = Table(title="Validation Result")

        table.add_column("Property", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("IP Address", str(ip_obj))
        table.add_row("Version", f"IPv{ip_obj.version}")
        table.add_row("Private", str(ip_obj.is_private))
        table.add_row("Global", str(ip_obj.is_global))
        table.add_row("Loopback", str(ip_obj.is_loopback))
        table.add_row("Multicast", str(ip_obj.is_multicast))

        console.print(table)

    except ValueError:

        console.print("\n[bold red]❌ Invalid IP Address[/bold red]")

    input("\nPress Enter to return to Main Menu...")