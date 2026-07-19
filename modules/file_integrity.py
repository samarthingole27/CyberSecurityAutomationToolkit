import hashlib
import os

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def calculate_hash(file_path):
    """Generate SHA-256 hash of a file"""

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:

            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def file_integrity_monitor():

    console.print(
        Panel.fit(
            "[bold cyan]File Integrity Monitor[/bold cyan]",
            border_style="blue"
        )
    )

    file_path = input("\nEnter full file path: ").strip()
    print(file_path)

    if not os.path.exists(file_path):
        console.print("[bold red]File not found![/bold red]")
        input("\nPress Enter to continue...")
        return

    file_hash = calculate_hash(file_path)

    file_name = os.path.basename(file_path)

    hash_file = os.path.join("hashes", file_name + ".sha256")

    if not os.path.exists(hash_file):

        with open(hash_file, "w") as f:
            f.write(file_hash)

        console.print("\n[bold green]Baseline hash created successfully.[/bold green]")

    else:

        with open(hash_file, "r") as f:
            original_hash = f.read().strip()

        table = Table(title="Integrity Result")

        table.add_column("File", style="cyan")
        table.add_column("Status", style="green")

        if file_hash == original_hash:
            table.add_row(file_name, "✔ Integrity Verified")
        else:
            table.add_row(file_name, "⚠ File Modified")

        console.print(table)

    input("\nPress Enter to return to Main Menu...")