from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.conversation_handed_to_person_event_type import (
    ConversationHandedToPersonEventType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.handoff import Handoff


T = TypeVar("T", bound="ConversationHandedToPersonEvent")


@_attrs_define
class ConversationHandedToPersonEvent:
    """
    Attributes:
        id (str): The event id, `evt_` prefixed. Dedupe on this. Example: evt_9pQ2vX7mKdR4tYb1nZ3sLwCe.
        created_at (datetime.datetime): When the event was recorded, ISO-8601 in UTC. Example: 2026-07-28T18:41:03Z.
        type_ (ConversationHandedToPersonEventType): Which event this is.
        data (Handoff): One time the WhatsApp assistant stopped in a customer's chat at one of
            your stores and handed it to a person. It is the object of the
            `conversation.handed_to_person` and `conversation.handoff_ended` events;
            it carries no numeric id of ours, and `id` is the only handle.

            Every field is read when the object is written, so an event carries the
            hand-off as it was at that moment, and a later event or a read of the
            same hand-off can differ: `customer_told` can turn false (the line that
            told the customer can fail to arrive), `order_id` and `summary` follow
            the chat. `ended_at` and `ended_by` of an ended hand-off do not change
            once you were told them.

            A hand-off is `open` while the chat still needs a person, and `ended`
            once it does not. A stop the clock gave back leaves the chat waiting
            for a person, so its hand-off stays `open` until the chat is cleared.

            `conversation_url` is the console address of the chat, for a person
            signed in to the restaurant. It is the one place a numeric id of ours
            appears, as part of that address, and never as a field to address
            anything by. Nobody else can open it.
        test (bool | Unset): Present, and true, only on a test event you asked for with
            `POST /v1/test_webhooks`. A real event does not carry the field at
            all. A test event's `data` is a sample whose ids resolve to nothing.
             Example: True.
    """

    id: str
    created_at: datetime.datetime
    type_: ConversationHandedToPersonEventType
    data: Handoff
    test: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        created_at = self.created_at.isoformat()

        type_ = self.type_.value

        data = self.data.to_dict()

        test = self.test

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "created_at": created_at,
                "type": type_,
                "data": data,
            }
        )
        if test is not UNSET:
            field_dict["test"] = test

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.handoff import Handoff

        d = dict(src_dict)
        id = d.pop("id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        type_ = ConversationHandedToPersonEventType(d.pop("type"))

        data = Handoff.from_dict(d.pop("data"))

        test = d.pop("test", UNSET)

        conversation_handed_to_person_event = cls(
            id=id,
            created_at=created_at,
            type_=type_,
            data=data,
            test=test,
        )

        conversation_handed_to_person_event.additional_properties = d
        return conversation_handed_to_person_event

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
