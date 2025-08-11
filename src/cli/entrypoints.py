import typer

def hello(name: str = "World"):
    typer.echo(f"Hello, {name}!")
    

def add(a: int, b: int):
    typer.echo(f"{a}+{b}={a+b}")