from sqlalchemy.orm import Session

from .models import User
from .security import hash_password


def create_admin_user(db: Session):

    admin = (
        db.query(User)
        .filter(User.username == "admin")
        .first()
    )

    if admin:
        return

    admin = User(
        username="admin",
        hashed_password=hash_password("admin123"),
        role="admin",
    )

    db.add(admin)
    db.commit()