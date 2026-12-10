from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.menu_item_result_error_type_0_details import (
        MenuItemResultErrorType0Details,
    )


T = TypeVar("T", bound="MenuItemResultErrorType0")


@_attrs_define
class MenuItemResultErrorType0:
    """Why the item was refused. Null when it was applied.

    Attributes:
        code (str): A stable name for the refusal (`sku_taken`, `stock_changed`, `validation_failed`, ...). Every code
            has a page under the errors section.
        param (None | str): The field of the item the refusal is about.
        message (str): A sentence for a person. Never match on it.
        details (MenuItemResultErrorType0Details | Unset): Facts to branch on, present only on the codes that carry
            them.
    """

    code: str
    param: None | str
    message: str
    details: MenuItemResultErrorType0Details | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        param: None | str
        param = self.param

        message = self.message

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "param": param,
                "message": message,
            }
        )
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.menu_item_result_error_type_0_details import (
            MenuItemResultErrorType0Details,
        )

        d = dict(src_dict)
        code = d.pop("code")

        def _parse_param(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        param = _parse_param(d.pop("param"))

        message = d.pop("message")

        _details = d.pop("details", UNSET)
        details: MenuItemResultErrorType0Details | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = MenuItemResultErrorType0Details.from_dict(_details)

        menu_item_result_error_type_0 = cls(
            code=code,
            param=param,
            message=message,
            details=details,
        )

        menu_item_result_error_type_0.additional_properties = d
        return menu_item_result_error_type_0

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
