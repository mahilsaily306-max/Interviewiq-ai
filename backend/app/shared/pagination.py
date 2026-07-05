from dataclasses import dataclass
from math import ceil


@dataclass
class Page:
    items: list
    page: int
    per_page: int
    total: int

    @property
    def pages(self) -> int:
        return max(1, ceil(self.total / self.per_page))

    @property
    def has_prev(self) -> bool:
        return self.page > 1

    @property
    def has_next(self) -> bool:
        return self.page < self.pages

    @property
    def prev_page(self) -> int | None:
        return self.page - 1 if self.has_prev else None

    @property
    def next_page(self) -> int | None:
        return self.page + 1 if self.has_next else None

    def to_dict(self) -> dict:
        return {
            "items": [i.to_dict() if hasattr(i, "to_dict") else i for i in self.items],
            "page": self.page,
            "per_page": self.per_page,
            "total": self.total,
            "pages": self.pages,
            "has_prev": self.has_prev,
            "has_next": self.has_next,
        }


class Paginator:
    def __init__(self, model, page: int = 1, per_page: int = 20) -> None:
        self.model = model
        self.page = max(1, page)
        self.per_page = min(max(1, per_page), 100)

    def execute(self) -> Page:
        query = self.model.query.filter_by(deleted_at=None) if hasattr(self.model, "deleted_at") else self.model.query
        total = query.count()
        items = query.order_by(self.model.id.desc()).offset((self.page - 1) * self.per_page).limit(self.per_page).all()
        return Page(items=items, page=self.page, per_page=self.per_page, total=total)
