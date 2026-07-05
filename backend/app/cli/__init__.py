import click
from flask.cli import AppGroup

from app.cli.cleanup import cleanup_command
from app.cli.create_admin import create_admin_command
from app.cli.digest import send_digest_command
from app.cli.reindex import reindex_command
from app.cli.seed import seed_command


def register_commands(app) -> None:
    app.cli.add_command(seed_command)
    app.cli.add_command(create_admin_command)
    app.cli.add_command(cleanup_command)
    app.cli.add_command(reindex_command)
    app.cli.add_command(send_digest_command)
