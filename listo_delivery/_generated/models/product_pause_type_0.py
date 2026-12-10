from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_pause_type_0_mode import ProductPauseType0Mode
from ..models.product_pause_type_0_set_by import ProductPauseType0SetBy

T = TypeVar("T", bound="ProductPauseType0")


@_attrs_define
class ProductPauseType0:
    """The dish's live pause at this branch. Null when it is not paused.

    Attributes:
        mode (ProductPauseType0Mode): `until_tomorrow` lifts by itself at `resumes_at`; `indefinite` stays until
            somebody lifts it.
        resumes_at (datetime.datetime | None): When an `until_tomorrow` pause lifts. Null on an `indefinite` one.
        set_by (ProductPauseType0SetBy): `api` for a pause a key of yours set, which `pause: null` lifts. `restaurant`
            for any other (the owner in the console, or the register), which the API never lifts.
    """

    mode: ProductPauseType0Mode
    resumes_at: datetime.datetime | None
    set_by: ProductPauseType0SetBy
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        resumes_at: None | str
        if isinstance(self.resumes_at, datetime.datetime):
            resumes_at = self.resumes_at.isoformat()
        else:
            resumes_at = self.resumes_at

        set_by = self.set_by.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mode": mode,
                "resumes_at": resumes_at,
                "set_by": set_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mode = ProductPauseType0Mode(d.pop("mode"))

        def _parse_resumes_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resumes_at_type_0 = datetime.datetime.fromisoformat(data)

                return resumes_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        resumes_at = _parse_resumes_at(d.pop("resumes_at"))

        set_by = ProductPauseType0SetBy(d.pop("set_by"))

        product_pause_type_0 = cls(
            mode=mode,
            resumes_at=resumes_at,
            set_by=set_by,
        )

        product_pause_type_0.additional_properties = d
        return product_pause_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
