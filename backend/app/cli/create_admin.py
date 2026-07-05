import click
from flask.cli import with_appcontext


@click.command("create-admin")
@click.argument("email")
@click.argument("password")
@with_appcontext
def create_admin_command(email, password) -> None:
    from app.core.database import db
    from app.modules.auth.models import Role, User

    if User.query.filter_by(email=email).first():
        click.echo(f"User {email} already exists")
        return

    u = User(email=email, username=email.split("@")[0], full_name="Admin", is_admin=True)
    u.set_password(password)
    role = Role.query.filter_by(name="admin").first()
    if role: u.role_id = role.id
    db.session.add(u)
    db.session.commit()
    click.echo(f"Admin {email} created")
