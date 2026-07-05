from abc import ABC, abstractmethod


class IUser(ABC):
    @abstractmethod
    def set_password(self, password: str): ...

    @abstractmethod
    def verify_password(self, password: str) -> bool: ...

    @abstractmethod
    def to_dict(self) -> dict: ...


class IAuthService(ABC):
    @abstractmethod
    def register(self, email: str, username: str, password: str, full_name: str = "") -> dict: ...

    @abstractmethod
    def login(self, email: str, password: str) -> dict: ...

    @abstractmethod
    def get_profile(self, user_id: int): ...
