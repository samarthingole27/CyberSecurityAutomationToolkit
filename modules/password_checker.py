import re
from rich.console import Console
from rich.panel import Panel

console = Console()


def password_strength_checker():

    console.print(
        Panel.fit(
            "[bold cyan]Password Strength Analyzer[/bold cyan]",
            border_style="blue"
        )
    )

    password = input("\nEnter Password: ")

    score = 0
    suggestions = []

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Password should contain at least 8 characters.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")

    console.print("\n[bold]Result[/bold]")
    console.print("-" * 40)

    if score == 5:
        console.print("[bold green]Password Strength : VERY STRONG[/bold green] 💪")

    elif score == 4:
        console.print("[bold cyan]Password Strength : STRONG[/bold cyan]")

    elif score == 3:
        console.print("[bold yellow]Password Strength : MEDIUM[/bold yellow]")

    elif score == 2:
        console.print("[bold orange3]Password Strength : WEAK[/bold orange3]")

    else:
        console.print("[bold red]Password Strength : VERY WEAK[/bold red]")

    console.print(f"\nSecurity Score : {score}/5")

    if suggestions:
        console.print("\n[bold yellow]Suggestions:[/bold yellow]")

        for suggestion in suggestions:
            console.print(f"• {suggestion}")

    else:
        console.print("\n[bold green]Excellent! Your password follows all recommended security rules.[/bold green]")

    input("\nPress Enter to return to Main Menu...")