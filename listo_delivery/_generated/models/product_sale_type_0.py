from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_sale_type_0_state import ProductSaleType0State

T = TypeVar("T", bound="ProductSaleType0")


@_attrs_define
class ProductSaleType0:
    """The dish's sale as this branch sees it. Null when it has none, and at a branch that has a price of its own (a sale
    is one price for the whole menu).

        Attributes:
            price_cents (int | None): The sale price in centavos. Null on a sale that takes a discount off the options of a
                dish an option group prices.
            starts_on (datetime.date): First day of the sale.
            ends_on (datetime.date): Last day of the sale, inclusive.
            state (ProductSaleType0State): Where the sale is today, on this branch's calendar.
    """

    price_cents: int | None
    starts_on: datetime.date
    ends_on: datetime.date
    state: ProductSaleType0State
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price_cents: int | None
        price_cents = self.price_cents

        starts_on = self.starts_on.isoformat()

        ends_on = self.ends_on.isoformat()

        state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "price_cents": price_cents,
                "starts_on": starts_on,
                "ends_on": ends_on,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_price_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        price_cents = _parse_price_cents(d.pop("price_cents"))

        starts_on = datetime.date.fromisoformat(d.pop("starts_on"))

        ends_on = datetime.date.fromisoformat(d.pop("ends_on"))

        state = ProductSaleType0State(d.pop("state"))

        product_sale_type_0 = cls(
            price_cents=price_cents,
            starts_on=starts_on,
            ends_on=ends_on,
            state=state,
        )

        product_sale_type_0.additional_properties = d
        return product_sale_type_0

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
