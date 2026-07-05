from dataclasses import dataclass


@dataclass
class RegisterRequest:
    email: str
    username: str
    password: str
    full_name: str = ""


@dataclass
class LoginRequest:
    email: str
    password: str


@dataclass
class UserProfile:
    id: int
    uuid: str
    email: str
    username: str
    full_name: str | None
    bio: str | None
    is_admin: bool
    created_at: str | None

    @classmethod
    def from_model(cls, user) -> "UserProfile":
        return cls(
            id=user.id, uuid=user.uuid, email=user.email, username=user.username,
            full_name=user.full_name, bio=user.bio, is_admin=user.is_admin,
            created_at=user.created_at.isoformat() if user.created_at else None,
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id, "uuid": self.uuid, "email": self.email, "username": self.username,
            "full_name": self.full_name, "bio": self.bio, "is_admin": self.is_admin,
            "created_at": self.created_at,
        }


@dataclass
class AuthResponse:
    user: UserProfile
    token: str

    def to_dict(self) -> dict:
        return {"user": self.user.to_dict(), "token": self.token}
