from dataclasses import dataclass
from dataclasses import fields as dataclass_fields
from typing import Any


def as_dict(obj) -> dict:
    return {f.name: getattr(obj, f.name) for f in dataclass_fields(obj) if getattr(obj, f.name) is not None}


def from_dict(cls: type, data: dict) -> Any:
    valid = {f.name: data[f.name] for f in dataclass_fields(cls) if f.name in data}
    return cls(**valid)
