from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reject_order_request_reason import RejectOrderRequestReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="RejectOrderRequest")


@_attrs_define
class RejectOrderRequest:
    """Why the order is turned down.

    Attributes:
        reason (RejectOrderRequestReason): The reason, one the restaurant can pick on its screen. `other` needs
            `note`; `out_of_stock` needs `out_of_stock_lines`.
        note (str | Unset): The restaurant's own words, which the customer reads. Required when
            `reason` is `other` and refused with any other reason.
             Example: Se acabo el gas..
        out_of_stock_lines (list[str] | Unset): The `id` of each line that ran out, as read on the order's `lines`.
            A dish the store counts is set to `0` and stays sold out until
            somebody restocks it (opening the store does not bring it back); a
            dish it does not count is taken off the menu at that store until it
            next opens. Required, and not empty, when `reason` is
            `out_of_stock`; refused with any other reason.
             Example: ['oln_4f9c2a77b1d04e3aa6c1e0d2'].
    """

    reason: RejectOrderRequestReason
    note: str | Unset = UNSET
    out_of_stock_lines: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason.value

        note = self.note

        out_of_stock_lines: list[str] | Unset = UNSET
        if not isinstance(self.out_of_stock_lines, Unset):
            out_of_stock_lines = self.out_of_stock_lines

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note
        if out_of_stock_lines is not UNSET:
            field_dict["out_of_stock_lines"] = out_of_stock_lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = RejectOrderRequestReason(d.pop("reason"))

        note = d.pop("note", UNSET)

        out_of_stock_lines = cast(list[str], d.pop("out_of_stock_lines", UNSET))

        reject_order_request = cls(
            reason=reason,
            note=note,
            out_of_stock_lines=out_of_stock_lines,
        )

        reject_order_request.additional_properties = d
        return reject_order_request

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
