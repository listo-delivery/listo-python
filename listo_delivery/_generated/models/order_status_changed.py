from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.order_snapshot_currency import OrderSnapshotCurrency
from ..models.order_snapshot_fulfillment import OrderSnapshotFulfillment
from ..models.order_snapshot_rejection_reason_type_1 import (
    OrderSnapshotRejectionReasonType1,
)
from ..models.order_snapshot_rejection_reason_type_2_type_1 import (
    OrderSnapshotRejectionReasonType2Type1,
)
from ..models.order_snapshot_rejection_reason_type_3_type_1 import (
    OrderSnapshotRejectionReasonType3Type1,
)
from ..models.order_snapshot_status import OrderSnapshotStatus
from ..models.order_status_changed_previous_status_type_1 import (
    OrderStatusChangedPreviousStatusType1,
)
from ..models.order_status_changed_previous_status_type_2_type_1 import (
    OrderStatusChangedPreviousStatusType2Type1,
)
from ..models.order_status_changed_previous_status_type_3_type_1 import (
    OrderStatusChangedPreviousStatusType3Type1,
)

if TYPE_CHECKING:
    from ..models.order_snapshot_customer import OrderSnapshotCustomer
    from ..models.order_snapshot_dropoff_type_0 import OrderSnapshotDropoffType0
    from ..models.order_snapshot_lines_item import OrderSnapshotLinesItem
    from ..models.order_snapshot_payment import OrderSnapshotPayment


T = TypeVar("T", bound="OrderStatusChanged")


@_attrs_define
class OrderStatusChanged:
    """The `data` of an `order.status_changed` event: the full order object,
    plus the status you were told before this one. Its lines carry an `id`
    from release 1.58.0 on (see `OrderSnapshot`).

        Attributes:
            id (str): The order id, `ord_` prefixed. Example: ord_4tQ9mXv7LbR2cN8sKdYh3WpZ.
            store_id (str): The `st_` id of the store that takes the order. Example: st_9pQ2vX7mKdR4tYb1nZ3sLwCe.
            code (str): The human order code the restaurant and the customer both quote. It
                is the same code the order's delivery carries as `code`. Unique per
                store, not globally, so never address an order by it: use `id`, or
                join to the delivery by `delivery_id`.
                 Example: LS-2048.
            status (OrderSnapshotStatus): `pending_confirmation`: the restaurant has been asked and has not
                answered yet. `preparing`: it accepted the order and is making it.
                `ready`: the food is ready to be handed over. `completed`: it was
                handed over, to the courier or to the customer at the counter.
                `rejected`: the restaurant did not accept it, and `rejection_reason`
                says why. `canceled`: it ended without the restaurant refusing it:
                the customer or the restaurant called it off, or Listo did (for
                example when no courier could be found). It can happen before the
                restaurant answered, so an order can go straight from
                `pending_confirmation` to `canceled`.

                `completed`, `rejected` and `canceled` are final. There is no
                status for an order that is still waiting for the customer to pay
                by card, because such an order is not listed yet.
                 Example: preparing.
            test (bool): True when the order was taken in test mode, and false for a live
                one. It is the mode the order was taken in, and it does not change
                if the store later changes mode.
                 Example: False.
            created_at (datetime.datetime): When the customer placed the order. Example: 2026-11-17T17:59:40Z.
            fulfillment (OrderSnapshotFulfillment): `delivery`: a courier brings it to the customer, and `dropoff` says
                where. `pickup`: the customer collects it at the counter, `dropoff`
                is null and `customer_fee_cents` is 0.
                 Example: delivery.
            payment (OrderSnapshotPayment): How the customer pays, and where that got to.
            lines (list[OrderSnapshotLinesItem]): What was ordered, in the order the customer gave it. Each line is a
                snapshot taken when the order was placed (or when the restaurant
                amended it), so changing the menu later never changes a placed
                order.
            subtotal_cents (int): The sum of the lines' `line_total_cents`, before any campaign offer. Example: 18700.
            offer_discount_cents (int): What a campaign offer took off the food in total: the sum of the
                lines' `offer_discount_cents`. 0 when the order used no offer.
                 Example: 0.
            food_cents (int): The food the customer pays: `subtotal_cents` minus
                `offer_discount_cents`.
                 Example: 18700.
            customer_fee_cents (int): What the customer pays for the delivery, already net of a delivery
                offer, so it can be 0 on a delivery order whose offer covered all of
                it. 0 on a pickup order.
                 Example: 4500.
            total_cents (int): What the customer pays in all: `food_cents` plus
                `customer_fee_cents`.
                 Example: 23200.
            currency (OrderSnapshotCurrency): Always `MXN`; every amount is in centavos of it. Example: MXN.
            customer (OrderSnapshotCustomer): Who placed the order.
            dropoff (None | OrderSnapshotDropoffType0): Where the order goes, on a delivery order. Null on a pickup order.
                The same object a delivery carries as `dropoff`; the name is the
                customer's.
            requested_for (datetime.datetime | None): The time the customer asked for the order. Null means as soon as
                possible.
                 Example: 2026-11-17T20:00:00Z.
            ready_at (datetime.datetime | None): The time the restaurant promised the order ready. Null until it
                accepts the order. It moves when the restaurant asks for more time,
                so read it again rather than keeping the first one you saw.
                 Example: 2026-11-17T18:30:00Z.
            rejection_reason (None | OrderSnapshotRejectionReasonType1 | OrderSnapshotRejectionReasonType2Type1 |
                OrderSnapshotRejectionReasonType3Type1): Why the restaurant did not accept the order, on a `rejected` order
                and null otherwise. `out_of_stock`: something ran out. `saturated`:
                the kitchen has too many orders. `closed`: the restaurant is closed.
                `other`: the restaurant wrote its own reason in `rejection_note`.
                `unanswered`: nobody at the restaurant answered in time.
                 Example: other.
            rejection_note (None | str): The restaurant's own words, only when `rejection_reason` is
                `other`. Null otherwise.
                 Example: Se acabo el gas..
            promotions (list[str]): The promotions the restaurant was running when the order arrived and
                that the order qualifies for, as the owner wrote them (a gift such as
                "Refresco de regalo"). They are promised with the order and are not
                part of any amount. Empty when there were none.
                 Example: ['Refresco de regalo'].
            delivery_id (None | str): The `dlv_` id of the order's delivery, once the restaurant accepted
                a delivery order and a courier was requested for it. Null on a
                pickup order and on an order not accepted yet. Read it with
                `GET /v1/deliveries/{id}`.
                 Example: dlv_7hK2mQ9xR4tV6bN1cZ8sLwYe.
            previous_status (None | OrderStatusChangedPreviousStatusType1 | OrderStatusChangedPreviousStatusType2Type1 |
                OrderStatusChangedPreviousStatusType3Type1): The last status you were told for this order, which is not
                always the status it had a moment ago: when two moves arrive as
                one event, this is the status before both. Null on the first
                event of an order. It can be `pending_confirmation` when the
                new status is `canceled`, because an order can be canceled
                before the restaurant answers.
    """

    id: str
    store_id: str
    code: str
    status: OrderSnapshotStatus
    test: bool
    created_at: datetime.datetime
    fulfillment: OrderSnapshotFulfillment
    payment: OrderSnapshotPayment
    lines: list[OrderSnapshotLinesItem]
    subtotal_cents: int
    offer_discount_cents: int
    food_cents: int
    customer_fee_cents: int
    total_cents: int
    currency: OrderSnapshotCurrency
    customer: OrderSnapshotCustomer
    dropoff: None | OrderSnapshotDropoffType0
    requested_for: datetime.datetime | None
    ready_at: datetime.datetime | None
    rejection_reason: (
        None
        | OrderSnapshotRejectionReasonType1
        | OrderSnapshotRejectionReasonType2Type1
        | OrderSnapshotRejectionReasonType3Type1
    )
    rejection_note: None | str
    promotions: list[str]
    delivery_id: None | str
    previous_status: (
        None
        | OrderStatusChangedPreviousStatusType1
        | OrderStatusChangedPreviousStatusType2Type1
        | OrderStatusChangedPreviousStatusType3Type1
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.order_snapshot_dropoff_type_0 import OrderSnapshotDropoffType0

        id = self.id

        store_id = self.store_id

        code = self.code

        status = self.status.value

        test = self.test

        created_at = self.created_at.isoformat()

        fulfillment = self.fulfillment.value

        payment = self.payment.to_dict()

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        subtotal_cents = self.subtotal_cents

        offer_discount_cents = self.offer_discount_cents

        food_cents = self.food_cents

        customer_fee_cents = self.customer_fee_cents

        total_cents = self.total_cents

        currency = self.currency.value

        customer = self.customer.to_dict()

        dropoff: dict[str, Any] | None
        if isinstance(self.dropoff, OrderSnapshotDropoffType0):
            dropoff = self.dropoff.to_dict()
        else:
            dropoff = self.dropoff

        requested_for: None | str
        if isinstance(self.requested_for, datetime.datetime):
            requested_for = self.requested_for.isoformat()
        else:
            requested_for = self.requested_for

        ready_at: None | str
        if isinstance(self.ready_at, datetime.datetime):
            ready_at = self.ready_at.isoformat()
        else:
            ready_at = self.ready_at

        rejection_reason: None | str
        if (
            isinstance(self.rejection_reason, OrderSnapshotRejectionReasonType1)
            or isinstance(self.rejection_reason, OrderSnapshotRejectionReasonType2Type1)
            or isinstance(self.rejection_reason, OrderSnapshotRejectionReasonType3Type1)
        ):
            rejection_reason = self.rejection_reason.value
        else:
            rejection_reason = self.rejection_reason

        rejection_note: None | str
        rejection_note = self.rejection_note

        promotions = self.promotions

        delivery_id: None | str
        delivery_id = self.delivery_id

        previous_status: None | str
        if (
            isinstance(self.previous_status, OrderStatusChangedPreviousStatusType1)
            or isinstance(
                self.previous_status, OrderStatusChangedPreviousStatusType2Type1
            )
            or isinstance(
                self.previous_status, OrderStatusChangedPreviousStatusType3Type1
            )
        ):
            previous_status = self.previous_status.value
        else:
            previous_status = self.previous_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "store_id": store_id,
                "code": code,
                "status": status,
                "test": test,
                "created_at": created_at,
                "fulfillment": fulfillment,
                "payment": payment,
                "lines": lines,
                "subtotal_cents": subtotal_cents,
                "offer_discount_cents": offer_discount_cents,
                "food_cents": food_cents,
                "customer_fee_cents": customer_fee_cents,
                "total_cents": total_cents,
                "currency": currency,
                "customer": customer,
                "dropoff": dropoff,
                "requested_for": requested_for,
                "ready_at": ready_at,
                "rejection_reason": rejection_reason,
                "rejection_note": rejection_note,
                "promotions": promotions,
                "delivery_id": delivery_id,
                "previous_status": previous_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_snapshot_customer import OrderSnapshotCustomer
        from ..models.order_snapshot_dropoff_type_0 import OrderSnapshotDropoffType0
        from ..models.order_snapshot_lines_item import OrderSnapshotLinesItem
        from ..models.order_snapshot_payment import OrderSnapshotPayment

        d = dict(src_dict)
        id = d.pop("id")

        store_id = d.pop("store_id")

        code = d.pop("code")

        status = OrderSnapshotStatus(d.pop("status"))

        test = d.pop("test")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        fulfillment = OrderSnapshotFulfillment(d.pop("fulfillment"))

        payment = OrderSnapshotPayment.from_dict(d.pop("payment"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = OrderSnapshotLinesItem.from_dict(lines_item_data)

            lines.append(lines_item)

        subtotal_cents = d.pop("subtotal_cents")

        offer_discount_cents = d.pop("offer_discount_cents")

        food_cents = d.pop("food_cents")

        customer_fee_cents = d.pop("customer_fee_cents")

        total_cents = d.pop("total_cents")

        currency = OrderSnapshotCurrency(d.pop("currency"))

        customer = OrderSnapshotCustomer.from_dict(d.pop("customer"))

        def _parse_dropoff(data: object) -> None | OrderSnapshotDropoffType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dropoff_type_0 = OrderSnapshotDropoffType0.from_dict(data)

                return dropoff_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrderSnapshotDropoffType0, data)

        dropoff = _parse_dropoff(d.pop("dropoff"))

        def _parse_requested_for(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requested_for_type_0 = datetime.datetime.fromisoformat(data)

                return requested_for_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        requested_for = _parse_requested_for(d.pop("requested_for"))

        def _parse_ready_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ready_at_type_0 = datetime.datetime.fromisoformat(data)

                return ready_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ready_at = _parse_ready_at(d.pop("ready_at"))

        def _parse_rejection_reason(
            data: object,
        ) -> (
            None
            | OrderSnapshotRejectionReasonType1
            | OrderSnapshotRejectionReasonType2Type1
            | OrderSnapshotRejectionReasonType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejection_reason_type_1 = OrderSnapshotRejectionReasonType1(data)

                return rejection_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejection_reason_type_2_type_1 = OrderSnapshotRejectionReasonType2Type1(
                    data
                )

                return rejection_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejection_reason_type_3_type_1 = OrderSnapshotRejectionReasonType3Type1(
                    data
                )

                return rejection_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | OrderSnapshotRejectionReasonType1
                | OrderSnapshotRejectionReasonType2Type1
                | OrderSnapshotRejectionReasonType3Type1,
                data,
            )

        rejection_reason = _parse_rejection_reason(d.pop("rejection_reason"))

        def _parse_rejection_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rejection_note = _parse_rejection_note(d.pop("rejection_note"))

        promotions = cast(list[str], d.pop("promotions"))

        def _parse_delivery_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        delivery_id = _parse_delivery_id(d.pop("delivery_id"))

        def _parse_previous_status(
            data: object,
        ) -> (
            None
            | OrderStatusChangedPreviousStatusType1
            | OrderStatusChangedPreviousStatusType2Type1
            | OrderStatusChangedPreviousStatusType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_1 = OrderStatusChangedPreviousStatusType1(data)

                return previous_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_2_type_1 = (
                    OrderStatusChangedPreviousStatusType2Type1(data)
                )

                return previous_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_status_type_3_type_1 = (
                    OrderStatusChangedPreviousStatusType3Type1(data)
                )

                return previous_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | OrderStatusChangedPreviousStatusType1
                | OrderStatusChangedPreviousStatusType2Type1
                | OrderStatusChangedPreviousStatusType3Type1,
                data,
            )

        previous_status = _parse_previous_status(d.pop("previous_status"))

        order_status_changed = cls(
            id=id,
            store_id=store_id,
            code=code,
            status=status,
            test=test,
            created_at=created_at,
            fulfillment=fulfillment,
            payment=payment,
            lines=lines,
            subtotal_cents=subtotal_cents,
            offer_discount_cents=offer_discount_cents,
            food_cents=food_cents,
            customer_fee_cents=customer_fee_cents,
            total_cents=total_cents,
            currency=currency,
            customer=customer,
            dropoff=dropoff,
            requested_for=requested_for,
            ready_at=ready_at,
            rejection_reason=rejection_reason,
            rejection_note=rejection_note,
            promotions=promotions,
            delivery_id=delivery_id,
            previous_status=previous_status,
        )

        order_status_changed.additional_properties = d
        return order_status_changed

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
