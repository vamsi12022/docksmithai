import typer
from orchestrator import run_agent

cli = typer.Typer()

@cli.command()
def optimize(path: str):
    report = run_agent(path)
    print(report)

if __name__ == "__main__":
    cli()