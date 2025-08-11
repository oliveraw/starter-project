import typer

from cli.entrypoints import add, hello

app = typer.Typer(help="a cool app")
app.command(name="hello")(hello)
app.command(name="add")(add)
