from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.menu_item_result_status import MenuItemResultStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.menu_item_result_error_type_0 import MenuItemResultErrorType0


T = TypeVar("T", bound="MenuItemResult")


@_attrs_define
class MenuItemResult:
    """What happened to one item of the call.

    Attributes:
        index (int): The item's place in the list you sent, from 0.
        sku (None | str): The item's sku (the dish's, when it was found).
        id (None | str): The dish id (`prd_`). Null when the item was refused before a dish was found or made.
        status (MenuItemResultStatus): `applied` items are committed. `refused` items changed nothing.
        error (MenuItemResultErrorType0 | None): Why the item was refused. Null when it was applied.
        stock (int | None | Unset): The count right after THIS item (null when not counted), not after the call: a later
            item that touches the same dish can change it again. Absent when the item did not touch the count.
    """

    index: int
    sku: None | str
    id: None | str
    status: MenuItemResultStatus
    error: MenuItemResultErrorType0 | None
    stock: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.menu_item_result_error_type_0 import MenuItemResultErrorType0

        index = self.index

        sku: None | str
        sku = self.sku

        id: None | str
        id = self.id

        status = self.status.value

        error: dict[str, Any] | None
        if isinstance(self.error, MenuItemResultErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error

        stock: int | None | Unset
        if isinstance(self.stock, Unset):
            stock = UNSET
        else:
            stock = self.stock

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "sku": sku,
                "id": id,
                "status": status,
                "error": error,
            }
        )
        if stock is not UNSET:
            field_dict["stock"] = stock

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.menu_item_result_error_type_0 import MenuItemResultErrorType0

        d = dict(src_dict)
        index = d.pop("index")

        def _parse_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sku = _parse_sku(d.pop("sku"))

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        status = MenuItemResultStatus(d.pop("status"))

        def _parse_error(data: object) -> MenuItemResultErrorType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = MenuItemResultErrorType0.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MenuItemResultErrorType0 | None, data)

        error = _parse_error(d.pop("error"))

        def _parse_stock(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stock = _parse_stock(d.pop("stock", UNSET))

        menu_item_result = cls(
            index=index,
            sku=sku,
            id=id,
            status=status,
            error=error,
            stock=stock,
        )

        menu_item_result.additional_properties = d
        return menu_item_result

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
