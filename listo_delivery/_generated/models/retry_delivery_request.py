from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RetryDeliveryRequest")


@_attrs_define
class RetryDeliveryRequest:
    """Optional. Send a body only to change the courier tip of the new attempt.

    Attributes:
        tip_cents (int | None | Unset): The courier tip of the new attempt, in centavos, from 0 to 100000. Leave it out,
            or send null, to keep the delivery's current tip. A number replaces it for this attempt, and 0 removes it. It
            comes out of your balance, on top of the delivery fee, and goes whole to the courier. A search that is already
            running cannot take a tip, and a retry starts a new one.
    """

    tip_cents: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tip_cents: int | None | Unset
        if isinstance(self.tip_cents, Unset):
            tip_cents = UNSET
        else:
            tip_cents = self.tip_cents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tip_cents is not UNSET:
            field_dict["tip_cents"] = tip_cents

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_tip_cents(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        tip_cents = _parse_tip_cents(d.pop("tip_cents", UNSET))

        retry_delivery_request = cls(
            tip_cents=tip_cents,
        )

        retry_delivery_request.additional_properties = d
        return retry_delivery_request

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
