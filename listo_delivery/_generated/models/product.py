from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.product_menu import ProductMenu
    from ..models.product_pause_type_0 import ProductPauseType0
    from ..models.product_sale_type_0 import ProductSaleType0


T = TypeVar("T", bound="Product")


@_attrs_define
class Product:
    """A dish as one store's branch sees it. Every value a branch can change is
    published twice, the branch's (`name`, `description`, `price_cents`) and
    the menu's own (`menu`), so a partner syncing prices never mistakes a
    branch's own name or price for the menu's.

        Attributes:
            id (str): The dish id, `prd_` prefixed. Name a dish by it in `POST /v1/stores/{store_id}/product_updates`.
                Example: prd_4bR8kM2wQ7xT1nV5cZ9pLdYe3a1f09c2.
            sku (None | str): The restaurant's own code for the dish, unique within the restaurant and compared ignoring
                case. Null on a dish made in the console that has none yet.
            name (str): The dish's name at this branch.
            description (None | str): The dish's description at this branch.
            price_cents (int | None): The regular price at this branch, in centavos, the branch's own price when it has one
                and the menu's otherwise. Null when nobody has priced the dish (or an option group sets its price, see
                `price_set_by_option_group`).
            current_price_cents (int | None): What a customer pays today at this branch, with a running sale applied.
            menu (ProductMenu): The restaurant's menu values, the same at every branch.
            category (str): The name of the menu section the dish is filed under.
            sale (None | ProductSaleType0): The dish's sale as this branch sees it. Null when it has none, and at a branch
                that has a price of its own (a sale is one price for the whole menu).
            stock (int | None): The units Listo may still sell of this dish at this branch. Null when the dish is not
                counted. `0` is
                sold out. Listo subtracts the units of its own orders when an order is placed and gives them back when it is
                canceled or rejected.
            pause (None | ProductPauseType0): The dish's live pause at this branch. Null when it is not paused.
            sold_here (bool): False when the branch does not sell the dish ("not sold here"). A menu decision, never a
                pause.
            price_set_by_option_group (bool): True when the dish's price comes from an option group (its sizes, say). Such a
                dish has no price of its own, and `price_cents` and `sale` are refused on it.
            created_at (datetime.datetime): When the dish was created, in UTC.
    """

    id: str
    sku: None | str
    name: str
    description: None | str
    price_cents: int | None
    current_price_cents: int | None
    menu: ProductMenu
    category: str
    sale: None | ProductSaleType0
    stock: int | None
    pause: None | ProductPauseType0
    sold_here: bool
    price_set_by_option_group: bool
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.product_pause_type_0 import ProductPauseType0
        from ..models.product_sale_type_0 import ProductSaleType0

        id = self.id

        sku: None | str
        sku = self.sku

        name = self.name

        description: None | str
        description = self.description

        price_cents: int | None
        price_cents = self.price_cents

        current_price_cents: int | None
        current_price_cents = self.current_price_cents

        menu = self.menu.to_dict()

        category = self.category

        sale: dict[str, Any] | None
        if isinstance(self.sale, ProductSaleType0):
            sale = self.sale.to_dict()
        else:
            sale = self.sale

        stock: int | None
        stock = self.stock

        pause: dict[str, Any] | None
        if isinstance(self.pause, ProductPauseType0):
            pause = self.pause.to_dict()
        else:
            pause = self.pause

        sold_here = self.sold_here

        price_set_by_option_group = self.price_set_by_option_group

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sku": sku,
                "name": name,
                "description": description,
                "price_cents": price_cents,
                "current_price_cents": current_price_cents,
                "menu": menu,
                "category": category,
                "sale": sale,
                "stock": stock,
                "pause": pause,
                "sold_here": sold_here,
                "price_set_by_option_group": price_set_by_option_group,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.product_menu import ProductMenu
        from ..models.product_pause_type_0 import ProductPauseType0
        from ..models.product_sale_type_0 import ProductSaleType0

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sku = _parse_sku(d.pop("sku"))

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_price_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        price_cents = _parse_price_cents(d.pop("price_cents"))

        def _parse_current_price_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        current_price_cents = _parse_current_price_cents(d.pop("current_price_cents"))

        menu = ProductMenu.from_dict(d.pop("menu"))

        category = d.pop("category")

        def _parse_sale(data: object) -> None | ProductSaleType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sale_type_0 = ProductSaleType0.from_dict(data)

                return sale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductSaleType0, data)

        sale = _parse_sale(d.pop("sale"))

        def _parse_stock(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        stock = _parse_stock(d.pop("stock"))

        def _parse_pause(data: object) -> None | ProductPauseType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pause_type_0 = ProductPauseType0.from_dict(data)

                return pause_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductPauseType0, data)

        pause = _parse_pause(d.pop("pause"))

        sold_here = d.pop("sold_here")

        price_set_by_option_group = d.pop("price_set_by_option_group")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        product = cls(
            id=id,
            sku=sku,
            name=name,
            description=description,
            price_cents=price_cents,
            current_price_cents=current_price_cents,
            menu=menu,
            category=category,
            sale=sale,
            stock=stock,
            pause=pause,
            sold_here=sold_here,
            price_set_by_option_group=price_set_by_option_group,
            created_at=created_at,
        )

        product.additional_properties = d
        return product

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
