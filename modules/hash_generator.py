import hashlib
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def hash_generator():

    console.print(
        Panel.fit(
            "[bold cyan]Hash Generator[/bold cyan]",
            border_style="blue"
        )
    )

    text = input("\nEnter text to generate hash: ")

    md5_hash = hashlib.md5(text.encode()).hexdigest()
    sha1_hash = hashlib.sha1(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()

    table = Table(title="Generated Hashes", header_style="bold magenta")

    table.add_column("Algorithm", style="cyan", justify="center")
    table.add_column("Hash Value", style="green")

    table.add_row("MD5", md5_hash)
    table.add_row("SHA-1", sha1_hash)
    table.add_row("SHA-256", sha256_hash)

    console.print(table)

    console.print("\n[bold yellow]Hash Information[/bold yellow]")
    console.print("• MD5     : Fast but not recommended for security.")
    console.print("• SHA-1   : Better than MD5 but considered insecure for many uses.")
    console.print("• SHA-256 : Strong and widely used for integrity verification.")

    input("\nPress Enter to return to Main Menu...")