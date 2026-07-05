import click
from flask.cli import with_appcontext


@click.command("reindex")
@with_appcontext
def reindex_command() -> None:
    click.echo("Reindexing... (stub)")
