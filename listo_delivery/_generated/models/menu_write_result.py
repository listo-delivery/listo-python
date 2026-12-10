from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.menu_item_result import MenuItemResult


T = TypeVar("T", bound="MenuWriteResult")


@_attrs_define
class MenuWriteResult:
    """The answer to a menu write that passed the request-level checks (the key, the store, the owner's permission, a body
    that is
    a list of 1 to 500 objects and the throttle: each answers its own error status instead of this). The call is one
    transaction:
    the applied items are committed together and a refused item is answered and skipped.

        Attributes:
            results (list[MenuItemResult]): One entry per item, in the order you sent them.
            applied (int): How many items were applied.
            refused (int): How many items were refused.
    """

    results: list[MenuItemResult]
    applied: int
    refused: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        applied = self.applied

        refused = self.refused

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "results": results,
                "applied": applied,
                "refused": refused,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.menu_item_result import MenuItemResult

        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = MenuItemResult.from_dict(results_item_data)

            results.append(results_item)

        applied = d.pop("applied")

        refused = d.pop("refused")

        menu_write_result = cls(
            results=results,
            applied=applied,
            refused=refused,
        )

        menu_write_result.additional_properties = d
        return menu_write_result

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
