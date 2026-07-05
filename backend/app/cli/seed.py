import click
from flask.cli import with_appcontext


@click.command("seed")
@with_appcontext
def seed_command() -> None:
    from app.core.database import db
    from app.modules.auth.models import Role, User

    if not Role.query.first():
        db.session.add_all([Role(name="admin"), Role(name="user")])
        db.session.commit()
        click.echo("Roles created.")

    if not User.query.filter_by(email="admin@interviewiq.ai").first():
        u = User(email="admin@interviewiq.ai", username="admin", full_name="Admin", is_admin=True)
        u.set_password("admin123")
        role = Role.query.filter_by(name="admin").first()
        if role: u.role_id = role.id
        db.session.add(u)
        db.session.commit()
        click.echo("Admin user created (admin@interviewiq.ai / admin123)")

    click.echo("Seed complete.")
