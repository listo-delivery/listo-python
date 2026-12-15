from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RetryDeliveryRequest")


@_attrs_define
class RetryDeliveryRequest:
    """Optional. Send a body only to change the courier incentive of the new attempt. The customer's tip (`tip_cents`)
    stays with the delivery and cannot be changed on a retry; a body that names it is refused with `422
    validation_failed`.

        Attributes:
            incentive_cents (int | None | Unset): The courier incentive of the new attempt, in centavos, from 0 to 100000.
                Leave it out, or send null, to keep the delivery's current incentive. A number replaces it for this attempt, and
                0 removes it. It comes out of your balance, on top of the delivery fee, plus 16% IVA, and goes whole to the
                courier, without the IVA. The incentive plus the delivery's customer tip (`tip_cents`) may not be more than
                100000, because they are paid to the courier as one tip; a retry over that is refused with `422
                validation_failed` on `incentive_cents`, and the message says the most the incentive may be. A search that is
                already running cannot take an incentive, and a retry starts a new one.
    """

    incentive_cents: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        incentive_cents: int | None | Unset
        if isinstance(self.incentive_cents, Unset):
            incentive_cents = UNSET
        else:
            incentive_cents = self.incentive_cents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if incentive_cents is not UNSET:
            field_dict["incentive_cents"] = incentive_cents

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_incentive_cents(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        incentive_cents = _parse_incentive_cents(d.pop("incentive_cents", UNSET))

        retry_delivery_request = cls(
            incentive_cents=incentive_cents,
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
