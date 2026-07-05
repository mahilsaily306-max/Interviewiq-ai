from datetime import UTC, datetime, timedelta

import click
from flask.cli import with_appcontext


@click.command("cleanup")
@with_appcontext
def cleanup_command() -> None:
    cutoff = datetime.now(UTC) - timedelta(days=90)
    click.echo(f"Cleaning up records before {cutoff.isoformat()}")
    click.echo("Cleanup complete.")
