from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UpdateProductItemSaleType0")


@_attrs_define
class UpdateProductItemSaleType0:
    """Writes the dish's sale, or removes it with `null`. Refused at a branch of a restaurant with several branches
    (`sale_not_available_at_branch`).

        Attributes:
            price_cents (int): The sale price in centavos.
            starts_on (datetime.date): First day, `YYYY-MM-DD`.
            ends_on (datetime.date): Last day, inclusive, `YYYY-MM-DD`.
    """

    price_cents: int
    starts_on: datetime.date
    ends_on: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_cents = self.price_cents

        starts_on = self.starts_on.isoformat()

        ends_on = self.ends_on.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "price_cents": price_cents,
                "starts_on": starts_on,
                "ends_on": ends_on,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        price_cents = d.pop("price_cents")

        starts_on = datetime.date.fromisoformat(d.pop("starts_on"))

        ends_on = datetime.date.fromisoformat(d.pop("ends_on"))

        update_product_item_sale_type_0 = cls(
            price_cents=price_cents,
            starts_on=starts_on,
            ends_on=ends_on,
        )

        update_product_item_sale_type_0.additional_properties = d
        return update_product_item_sale_type_0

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
