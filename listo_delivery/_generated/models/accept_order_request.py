from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AcceptOrderRequest")


@_attrs_define
class AcceptOrderRequest:
    """How the order is accepted. Send `prep_minutes` or `ready_time` unless the
    customer asked for a later time and you keep it; every other field is
    optional.

        Attributes:
            prep_minutes (int | Unset): In how many minutes the food is ready, one of the values the
                restaurant's screen offers for this order (0 is ready now; the usual
                set is 0, 10, 15, 25 and 40, plus the store's own usual time). A
                value that is not offered is refused, and the message lists the ones
                that are.
                 Example: 25.
            ready_time (str | Unset): The time the food is ready instead, `HH:MM` (24 hours) on the store's
                own clock, on the day the order is for. A time that has passed, is
                too soon to book a courier, or is outside the store's hours is
                refused with the reason.
                 Example: 13:40.
            four_wheel (bool | Unset): Send the trip by car where a car is possible. Ignored on a counter pickup order.
            request_dropoff_pincode (bool | Unset): `true` makes the courier ask the customer for the delivery code on
                this order. Leave it out and the business's own setting decides.
                `false` is refused: no code is switched off from here. An order
                worth more than $1,000 always carries the code.
    """

    prep_minutes: int | Unset = UNSET
    ready_time: str | Unset = UNSET
    four_wheel: bool | Unset = UNSET
    request_dropoff_pincode: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prep_minutes = self.prep_minutes

        ready_time = self.ready_time

        four_wheel = self.four_wheel

        request_dropoff_pincode = self.request_dropoff_pincode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if prep_minutes is not UNSET:
            field_dict["prep_minutes"] = prep_minutes
        if ready_time is not UNSET:
            field_dict["ready_time"] = ready_time
        if four_wheel is not UNSET:
            field_dict["four_wheel"] = four_wheel
        if request_dropoff_pincode is not UNSET:
            field_dict["request_dropoff_pincode"] = request_dropoff_pincode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        prep_minutes = d.pop("prep_minutes", UNSET)

        ready_time = d.pop("ready_time", UNSET)

        four_wheel = d.pop("four_wheel", UNSET)

        request_dropoff_pincode = d.pop("request_dropoff_pincode", UNSET)

        accept_order_request = cls(
            prep_minutes=prep_minutes,
            ready_time=ready_time,
            four_wheel=four_wheel,
            request_dropoff_pincode=request_dropoff_pincode,
        )

        accept_order_request.additional_properties = d
        return accept_order_request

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
