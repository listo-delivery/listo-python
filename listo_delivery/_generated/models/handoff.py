from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.handoff_ended_by_type_1 import HandoffEndedByType1
from ..models.handoff_ended_by_type_2_type_1 import HandoffEndedByType2Type1
from ..models.handoff_ended_by_type_3_type_1 import HandoffEndedByType3Type1
from ..models.handoff_kind import HandoffKind
from ..models.handoff_reason_locale_type_1 import HandoffReasonLocaleType1
from ..models.handoff_reason_locale_type_2_type_1 import HandoffReasonLocaleType2Type1
from ..models.handoff_reason_locale_type_3_type_1 import HandoffReasonLocaleType3Type1
from ..models.handoff_status import HandoffStatus
from ..models.handoff_summary_locale_type_1 import HandoffSummaryLocaleType1
from ..models.handoff_summary_locale_type_2_type_1 import HandoffSummaryLocaleType2Type1
from ..models.handoff_summary_locale_type_3_type_1 import HandoffSummaryLocaleType3Type1

if TYPE_CHECKING:
    from ..models.handoff_customer import HandoffCustomer


T = TypeVar("T", bound="Handoff")


@_attrs_define
class Handoff:
    """One time the WhatsApp assistant stopped in a customer's chat at one of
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

        Attributes:
            id (str): The hand-off id, `hof_` prefixed. Example: hof_5nW2kR8xTq1dYb7mVc3sLhPz.
            conversation_id (str): The `cnv_` id of the customer's chat. Every hand-off of one chat
                carries the same one.
                 Example: cnv_8dK3pQ7vXm2tNb5yRc1sLwHa.
            store_id (None | str): The `st_` id of the store the chat was at when the assistant
                stopped. Null when the chat had not chosen a branch of the
                restaurant yet.
                 Example: st_9pQ2vX7mKdR4tYb1nZ3sLwCe.
            test (bool): True when the store was in test mode when the assistant stopped, and
                false for a live one. It does not change if the store later
                changes mode.
                 Example: False.
            status (HandoffStatus): `open`: the chat still needs a person. `ended`: it no longer does,
                and `ended_at` and `ended_by` say when and how. An ended hand-off
                never reopens.
                 Example: open.
            kind (HandoffKind): `assistant_paused`: the assistant stopped answering in this chat
                until it is handed back. `assistant_continues`: she keeps answering
                and a person owes the chat something as well, such as a question
                she could not answer.
                 Example: assistant_paused.
            customer_told (bool): Whether the customer was told a person will write. It is read when
                the object is written and can turn false after the first event: the
                line that told them can fail to arrive.
                 Example: True.
            summary (None | str): One sentence saying why the assistant stopped, for the person who
                takes the chat, in the restaurant's language (`summary_locale`).
                It never quotes the customer's own words. Null when the reason is
                not known.
                 Example: El asistente te pasó el chat: el cliente pidió hablar con una persona..
            summary_locale (HandoffSummaryLocaleType1 | HandoffSummaryLocaleType2Type1 | HandoffSummaryLocaleType3Type1 |
                None): The language `summary` is written in. Null exactly when `summary` is. Example: es-MX.
            reason (None | str): The assistant's own one-sentence reason for handing the chat over,
                exactly as she wrote it, in `reason_locale`. Null when she gave
                none.
                 Example: El cliente quiere cambiar la dirección de un pedido que ya salió..
            reason_locale (HandoffReasonLocaleType1 | HandoffReasonLocaleType2Type1 | HandoffReasonLocaleType3Type1 | None):
                The language `reason` is written in. Null exactly when `reason` is. Example: es-MX.
            customer (HandoffCustomer): Who wrote to the restaurant.
            order_id (None | str): The `ord_` id of the customer's newest order that is still in
                progress at one of your stores in the same mode, when there is one,
                so your screen can show the chat beside its order. Null when the
                customer has none.
                 Example: ord_4tQ9mXv7LbR2cN8sKdYh3WpZ.
            conversation_url (str): The console address of the chat, for a person signed in to the
                restaurant. Anybody else gets a not found. It is an address to open
                and not an id to store: its path carries a number of ours.
                 Example: https://admin.listo.delivery/conversations/48213.
            stopped_at (datetime.datetime): When the assistant stopped. Example: 2026-12-11T18:20:00Z.
            ended_at (datetime.datetime | None): When the chat stopped needing a person. Null while the hand-off is `open`.
            ended_by (HandoffEndedByType1 | HandoffEndedByType2Type1 | HandoffEndedByType3Type1 | None): The act that made
                the chat stop needing a person. `handed_back`: a
                person at the restaurant gave the chat back to the assistant.
                `resolved`: a person marked it as handled. `timed_out`: the
                assistant's stop ran out its time and nobody was left waiting.
                `assistant_switched_off`: a person switched the assistant off for
                this chat, so it is theirs. `cleared_automatically`: the restaurant
                answered, or nothing was left to answer, and Listo cleared it.
                `customer_moved_on`: the customer wrote about something else and
                the assistant took the chat back. `limit_raised`: the stop was
                about an order amount above the limit and Listo raised it. Null
                while the hand-off is `open`.
    """

    id: str
    conversation_id: str
    store_id: None | str
    test: bool
    status: HandoffStatus
    kind: HandoffKind
    customer_told: bool
    summary: None | str
    summary_locale: (
        HandoffSummaryLocaleType1
        | HandoffSummaryLocaleType2Type1
        | HandoffSummaryLocaleType3Type1
        | None
    )
    reason: None | str
    reason_locale: (
        HandoffReasonLocaleType1
        | HandoffReasonLocaleType2Type1
        | HandoffReasonLocaleType3Type1
        | None
    )
    customer: HandoffCustomer
    order_id: None | str
    conversation_url: str
    stopped_at: datetime.datetime
    ended_at: datetime.datetime | None
    ended_by: (
        HandoffEndedByType1 | HandoffEndedByType2Type1 | HandoffEndedByType3Type1 | None
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        conversation_id = self.conversation_id

        store_id: None | str
        store_id = self.store_id

        test = self.test

        status = self.status.value

        kind = self.kind.value

        customer_told = self.customer_told

        summary: None | str
        summary = self.summary

        summary_locale: None | str
        if (
            isinstance(self.summary_locale, HandoffSummaryLocaleType1)
            or isinstance(self.summary_locale, HandoffSummaryLocaleType2Type1)
            or isinstance(self.summary_locale, HandoffSummaryLocaleType3Type1)
        ):
            summary_locale = self.summary_locale.value
        else:
            summary_locale = self.summary_locale

        reason: None | str
        reason = self.reason

        reason_locale: None | str
        if (
            isinstance(self.reason_locale, HandoffReasonLocaleType1)
            or isinstance(self.reason_locale, HandoffReasonLocaleType2Type1)
            or isinstance(self.reason_locale, HandoffReasonLocaleType3Type1)
        ):
            reason_locale = self.reason_locale.value
        else:
            reason_locale = self.reason_locale

        customer = self.customer.to_dict()

        order_id: None | str
        order_id = self.order_id

        conversation_url = self.conversation_url

        stopped_at = self.stopped_at.isoformat()

        ended_at: None | str
        if isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        ended_by: None | str
        if (
            isinstance(self.ended_by, HandoffEndedByType1)
            or isinstance(self.ended_by, HandoffEndedByType2Type1)
            or isinstance(self.ended_by, HandoffEndedByType3Type1)
        ):
            ended_by = self.ended_by.value
        else:
            ended_by = self.ended_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "conversation_id": conversation_id,
                "store_id": store_id,
                "test": test,
                "status": status,
                "kind": kind,
                "customer_told": customer_told,
                "summary": summary,
                "summary_locale": summary_locale,
                "reason": reason,
                "reason_locale": reason_locale,
                "customer": customer,
                "order_id": order_id,
                "conversation_url": conversation_url,
                "stopped_at": stopped_at,
                "ended_at": ended_at,
                "ended_by": ended_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.handoff_customer import HandoffCustomer

        d = dict(src_dict)
        id = d.pop("id")

        conversation_id = d.pop("conversation_id")

        def _parse_store_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        store_id = _parse_store_id(d.pop("store_id"))

        test = d.pop("test")

        status = HandoffStatus(d.pop("status"))

        kind = HandoffKind(d.pop("kind"))

        customer_told = d.pop("customer_told")

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        def _parse_summary_locale(
            data: object,
        ) -> (
            HandoffSummaryLocaleType1
            | HandoffSummaryLocaleType2Type1
            | HandoffSummaryLocaleType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                summary_locale_type_1 = HandoffSummaryLocaleType1(data)

                return summary_locale_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                summary_locale_type_2_type_1 = HandoffSummaryLocaleType2Type1(data)

                return summary_locale_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                summary_locale_type_3_type_1 = HandoffSummaryLocaleType3Type1(data)

                return summary_locale_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                HandoffSummaryLocaleType1
                | HandoffSummaryLocaleType2Type1
                | HandoffSummaryLocaleType3Type1
                | None,
                data,
            )

        summary_locale = _parse_summary_locale(d.pop("summary_locale"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_reason_locale(
            data: object,
        ) -> (
            HandoffReasonLocaleType1
            | HandoffReasonLocaleType2Type1
            | HandoffReasonLocaleType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_locale_type_1 = HandoffReasonLocaleType1(data)

                return reason_locale_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_locale_type_2_type_1 = HandoffReasonLocaleType2Type1(data)

                return reason_locale_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_locale_type_3_type_1 = HandoffReasonLocaleType3Type1(data)

                return reason_locale_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                HandoffReasonLocaleType1
                | HandoffReasonLocaleType2Type1
                | HandoffReasonLocaleType3Type1
                | None,
                data,
            )

        reason_locale = _parse_reason_locale(d.pop("reason_locale"))

        customer = HandoffCustomer.from_dict(d.pop("customer"))

        def _parse_order_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        order_id = _parse_order_id(d.pop("order_id"))

        conversation_url = d.pop("conversation_url")

        stopped_at = datetime.datetime.fromisoformat(d.pop("stopped_at"))

        def _parse_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ended_at = _parse_ended_at(d.pop("ended_at"))

        def _parse_ended_by(
            data: object,
        ) -> (
            HandoffEndedByType1
            | HandoffEndedByType2Type1
            | HandoffEndedByType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_by_type_1 = HandoffEndedByType1(data)

                return ended_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_by_type_2_type_1 = HandoffEndedByType2Type1(data)

                return ended_by_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_by_type_3_type_1 = HandoffEndedByType3Type1(data)

                return ended_by_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                HandoffEndedByType1
                | HandoffEndedByType2Type1
                | HandoffEndedByType3Type1
                | None,
                data,
            )

        ended_by = _parse_ended_by(d.pop("ended_by"))

        handoff = cls(
            id=id,
            conversation_id=conversation_id,
            store_id=store_id,
            test=test,
            status=status,
            kind=kind,
            customer_told=customer_told,
            summary=summary,
            summary_locale=summary_locale,
            reason=reason,
            reason_locale=reason_locale,
            customer=customer,
            order_id=order_id,
            conversation_url=conversation_url,
            stopped_at=stopped_at,
            ended_at=ended_at,
            ended_by=ended_by,
        )

        handoff.additional_properties = d
        return handoff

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
