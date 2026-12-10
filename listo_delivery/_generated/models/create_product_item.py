from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_product_item_pause import CreateProductItemPause
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateProductItem")


@_attrs_define
class CreateProductItem:
    """One dish to create.

    Attributes:
        sku (str): The restaurant's own code for the dish. Required, so every dish you create can be found again. One
            the restaurant already holds is refused for this item with `sku_taken`. Example: PAS-1.
        name (str): The dish's name, at most 80 characters. Example: Taco al pastor.
        category (str): The menu section, found by its name ignoring accents and case and created at the end of the menu
            when there is none. Example: Tacos.
        price_cents (int): The MENU price in centavos, whichever branch the call came through. Example: 3000.
        description (str | Unset): The dish's description, at most 300 characters.
        stock (int | Unset): Start counting the dish at this branch with this many units. Leave it out to leave the dish
            uncounted.
        pause (CreateProductItemPause | Unset): Start the dish paused at this branch.
        sold_here (bool | Unset): `false` creates the dish but does not sell it at this branch.
    """

    sku: str
    name: str
    category: str
    price_cents: int
    description: str | Unset = UNSET
    stock: int | Unset = UNSET
    pause: CreateProductItemPause | Unset = UNSET
    sold_here: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        name = self.name

        category = self.category

        price_cents = self.price_cents

        description = self.description

        stock = self.stock

        pause: str | Unset = UNSET
        if not isinstance(self.pause, Unset):
            pause = self.pause.value

        sold_here = self.sold_here

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sku": sku,
                "name": name,
                "category": category,
                "price_cents": price_cents,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if stock is not UNSET:
            field_dict["stock"] = stock
        if pause is not UNSET:
            field_dict["pause"] = pause
        if sold_here is not UNSET:
            field_dict["sold_here"] = sold_here

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sku = d.pop("sku")

        name = d.pop("name")

        category = d.pop("category")

        price_cents = d.pop("price_cents")

        description = d.pop("description", UNSET)

        stock = d.pop("stock", UNSET)

        _pause = d.pop("pause", UNSET)
        pause: CreateProductItemPause | Unset
        if isinstance(_pause, Unset):
            pause = UNSET
        else:
            pause = CreateProductItemPause(_pause)

        sold_here = d.pop("sold_here", UNSET)

        create_product_item = cls(
            sku=sku,
            name=name,
            category=category,
            price_cents=price_cents,
            description=description,
            stock=stock,
            pause=pause,
            sold_here=sold_here,
        )

        create_product_item.additional_properties = d
        return create_product_item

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
