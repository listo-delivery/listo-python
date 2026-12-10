from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_product_item_pause_type_1 import UpdateProductItemPauseType1
from ..models.update_product_item_pause_type_2_type_1 import (
    UpdateProductItemPauseType2Type1,
)
from ..models.update_product_item_pause_type_3_type_1 import (
    UpdateProductItemPauseType3Type1,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_product_item_sale_type_0 import UpdateProductItemSaleType0


T = TypeVar("T", bound="UpdateProductItem")


@_attrs_define
class UpdateProductItem:
    """One change to a dish. Name the dish with `id` or `sku` (at least one of
    them: an item with neither is refused on its own with `validation_failed`
    and `param: id`, inside the `200`, and the rest of the call is applied);
    with both, `id` names it and `sku` is set (only on a dish that has none).
    Every other field is optional, and a field you leave out is not touched.

        Attributes:
            id (str | Unset): The dish id (`prd_`).
            sku (str | Unset): Names the dish when there is no `id`. With an `id`, gives a dish that has no sku this one.
            price_cents (int | Unset): The price in centavos. At a restaurant with one branch it is the menu price. At a
                branch of several it is that branch's own price (the menu price and the other branches do not move; sending the
                menu's price removes the branch's), and only for a dish that already has a menu price: a dish with none is
                refused for that item with `validation_failed`.
            sale (None | Unset | UpdateProductItemSaleType0): Writes the dish's sale, or removes it with `null`. Refused at
                a branch of a restaurant with several branches (`sale_not_available_at_branch`).
            stock (int | None | Unset): Sets the count of units Listo may still sell at this branch. `null` stops counting
                the dish.
            expected_stock (int | None | Unset): The count you last read. Beside `stock` only. The item is refused with
                `stock_changed` and the current count when the stored count differs from this value at the moment of the write
                (`null` meaning "not counted"). It is a check on the current count and never protection against a repeat: a
                count that went back to this value is accepted. Retry a call whose answer you lost with the same body and the
                same `Idempotency-Key` within 24 hours.
            stock_adjustment (int | Unset): Adds this many units to the count (negative subtracts), atomically. Refused if
                it would go below zero (`stock_below_zero`) or if the dish is not counted (`stock_not_counted`). Not with
                `stock`. After a lost answer, repeat the same body with the same `Idempotency-Key` within 24 hours: the outcome
                of the lost call is unknown (it may have been applied), and a new key can apply the adjustment twice.
            pause (None | Unset | UpdateProductItemPauseType1 | UpdateProductItemPauseType2Type1 |
                UpdateProductItemPauseType3Type1): Pauses the dish at this branch (a pause of yours, `set_by` `api`). `null`
                lifts a pause your key set and never one the restaurant or its register set.
            sold_here (bool | Unset): `false` stops selling the dish at this branch (a menu decision, not a pause); `true`
                sells it again.
            name (str | Unset): The menu's name for the dish, at most 80 characters.
            description (str | Unset): The menu's description, at most 300 characters. An empty string removes it.
            category (str | Unset): Moves the dish to this menu section (found by name, created when missing).
    """

    id: str | Unset = UNSET
    sku: str | Unset = UNSET
    price_cents: int | Unset = UNSET
    sale: None | Unset | UpdateProductItemSaleType0 = UNSET
    stock: int | None | Unset = UNSET
    expected_stock: int | None | Unset = UNSET
    stock_adjustment: int | Unset = UNSET
    pause: (
        None
        | Unset
        | UpdateProductItemPauseType1
        | UpdateProductItemPauseType2Type1
        | UpdateProductItemPauseType3Type1
    ) = UNSET
    sold_here: bool | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    category: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_product_item_sale_type_0 import UpdateProductItemSaleType0

        id = self.id

        sku = self.sku

        price_cents = self.price_cents

        sale: dict[str, Any] | None | Unset
        if isinstance(self.sale, Unset):
            sale = UNSET
        elif isinstance(self.sale, UpdateProductItemSaleType0):
            sale = self.sale.to_dict()
        else:
            sale = self.sale

        stock: int | None | Unset
        if isinstance(self.stock, Unset):
            stock = UNSET
        else:
            stock = self.stock

        expected_stock: int | None | Unset
        if isinstance(self.expected_stock, Unset):
            expected_stock = UNSET
        else:
            expected_stock = self.expected_stock

        stock_adjustment = self.stock_adjustment

        pause: None | str | Unset
        if isinstance(self.pause, Unset):
            pause = UNSET
        elif (
            isinstance(self.pause, UpdateProductItemPauseType1)
            or isinstance(self.pause, UpdateProductItemPauseType2Type1)
            or isinstance(self.pause, UpdateProductItemPauseType3Type1)
        ):
            pause = self.pause.value
        else:
            pause = self.pause

        sold_here = self.sold_here

        name = self.name

        description = self.description

        category = self.category

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if price_cents is not UNSET:
            field_dict["price_cents"] = price_cents
        if sale is not UNSET:
            field_dict["sale"] = sale
        if stock is not UNSET:
            field_dict["stock"] = stock
        if expected_stock is not UNSET:
            field_dict["expected_stock"] = expected_stock
        if stock_adjustment is not UNSET:
            field_dict["stock_adjustment"] = stock_adjustment
        if pause is not UNSET:
            field_dict["pause"] = pause
        if sold_here is not UNSET:
            field_dict["sold_here"] = sold_here
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if category is not UNSET:
            field_dict["category"] = category

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.update_product_item_sale_type_0 import UpdateProductItemSaleType0

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        sku = d.pop("sku", UNSET)

        price_cents = d.pop("price_cents", UNSET)

        def _parse_sale(data: object) -> None | Unset | UpdateProductItemSaleType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sale_type_0 = UpdateProductItemSaleType0.from_dict(data)

                return sale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateProductItemSaleType0, data)

        sale = _parse_sale(d.pop("sale", UNSET))

        def _parse_stock(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stock = _parse_stock(d.pop("stock", UNSET))

        def _parse_expected_stock(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expected_stock = _parse_expected_stock(d.pop("expected_stock", UNSET))

        stock_adjustment = d.pop("stock_adjustment", UNSET)

        def _parse_pause(
            data: object,
        ) -> (
            None
            | Unset
            | UpdateProductItemPauseType1
            | UpdateProductItemPauseType2Type1
            | UpdateProductItemPauseType3Type1
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pause_type_1 = UpdateProductItemPauseType1(data)

                return pause_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pause_type_2_type_1 = UpdateProductItemPauseType2Type1(data)

                return pause_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pause_type_3_type_1 = UpdateProductItemPauseType3Type1(data)

                return pause_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | Unset
                | UpdateProductItemPauseType1
                | UpdateProductItemPauseType2Type1
                | UpdateProductItemPauseType3Type1,
                data,
            )

        pause = _parse_pause(d.pop("pause", UNSET))

        sold_here = d.pop("sold_here", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        category = d.pop("category", UNSET)

        update_product_item = cls(
            id=id,
            sku=sku,
            price_cents=price_cents,
            sale=sale,
            stock=stock,
            expected_stock=expected_stock,
            stock_adjustment=stock_adjustment,
            pause=pause,
            sold_here=sold_here,
            name=name,
            description=description,
            category=category,
        )

        update_product_item.additional_properties = d
        return update_product_item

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
