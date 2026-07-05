import click
from flask.cli import with_appcontext


@click.command("send-digest")
@with_appcontext
def send_digest_command():
    from app.services.email_service import send_weekly_digest
    count = send_weekly_digest()
    click.echo(f"Weekly digest sent to {count} users")
