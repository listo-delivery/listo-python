from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.store_event_data_access_tier import StoreEventDataAccessTier
from ..models.store_event_data_billing import StoreEventDataBilling
from ..models.store_event_data_default_fee_split_mode import (
    StoreEventDataDefaultFeeSplitMode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.store_event_data_add_ons_type_0 import StoreEventDataAddOnsType0
    from ..models.store_event_data_order_value_limits import (
        StoreEventDataOrderValueLimits,
    )
    from ..models.store_event_data_plan_type_0 import StoreEventDataPlanType0


T = TypeVar("T", bound="StoreEventData")


@_attrs_define
class StoreEventData:
    """The shape of a store as an event carries it: every field of `Store`,
    with `branch_of` optional. It is the `data` of `store.updated` and
    `store.connected`.

    `menu_editable` in an event is its value when the event was recorded, not
    the store's value now: read the store (`GET /v1/stores/{id}`) for the
    current answer. A store event recorded before the menu routes is returned
    unchanged too, so it has no `menu_editable`.

    A store event recorded before release 1.56.0 is returned unchanged (the
    event list, the fetch and a resend deliver the stored event), so it has
    no `branch_of`. That says nothing about whether the store shared an
    account then: read the store (`GET /v1/stores/{id}`) for the current
    answer. An event recorded from 1.56.0 on carries it, `null` when there
    is nothing to name.

    A store event recorded before `customer_whatsapp_enabled` was added is
    returned unchanged too, so it does not carry it: read the store
    (`GET /v1/stores/{id}`) for the current answer.

        Attributes:
            id (str): The store id, `st_` prefixed. Example: st_4bR8kM2wQ7xT1nV5cZ9pLdYe.
            external_id (None | str): Your own reference for this location, if you sent one. Unique per
                key world, and filterable on the list, so you can reconcile against
                your own store book without storing our ids.
                 Example: pos-store-41.
            name (str): The name you gave the store; for a restaurant that connected an
                account with several branches, the business and the branch, the way
                its own customers read it (`Tortería La Mera Mera, Zapopan`). A
                branch whose own name already begins with the business's name, such
                as `Tortería La Mera Mera Centro`, is published as it is. When
                you send a name, a value that begins with the store's business name
                and a comma is read as that business plus the branch, so sending back
                the name you read changes nothing.
            phone (str): E.164, normalized on the way in.
            street (str):
            apt_unit (None | str):
            lat (float | None):
            lng (float | None):
            pickup_notes (None | str): Standing instructions for the courier collecting here.
            timezone (str): The IANA zone the store keeps its hours in, normalized to one
                spelling per zone. Derived from the store's coordinates, and
                re-derived whenever the store's position moves. A zone you send
                yourself is used only when the position cannot answer (a store with
                no coordinates, or a position no zone claims), and one that
                disagrees with the position is neither stored nor treated as an
                error.
                 Example: America/Mexico_City.
            default_business_fee_share (int): The share of the delivery fee this store covers by default, as a
                percentage. The rest is charged to the customer. In force only when
                `default_fee_split_mode` is `percent`; in either amount mode this is
                the percentage the store keeps for when it goes back to one.
            default_fee_split_mode (StoreEventDataDefaultFeeSplitMode): Which shape this store's default split has, and
                therefore which of
                the two fields above and below is in force. `percent` splits the fee
                by `default_business_fee_share`; `business_amount` means the store
                covers up to `default_fee_split_amount_cents` of it and the customer
                pays the rest; `customer_amount` is the mirror, the customer paying
                up to that amount and the store covering the rest. `distance` means
                the restaurant set delivery by distance in its own Listo console
                (a store with the full console can): the customer pays an amount
                that depends on how far the trip is, and the store covers the rest.
                In `distance` mode `default_business_fee_share` and
                `default_fee_split_amount_cents` are not the split in force, and
                the table itself is not published. Treat it as set by the
                restaurant. Sending `default_business_fee_share` on the store
                replaces it with that percent, and a split on a delivery overrides
                it for that delivery. You can never send `distance` yourself.

                Read-only. It is set by the restaurant in its own Listo console, and
                sending `default_business_fee_share` on a create or an update moves
                the store back to `percent`.
            default_fee_split_amount_cents (int | None): The amount the two amount modes divide the fee by, in cents. Null
                in
                `percent` and `distance` mode, and never null in either amount mode.
                Read-only.
            access_tier (StoreEventDataAccessTier): How much of Listo the store itself uses. An `api_only` store's
                deliveries spend your balance, and a `wallet` or `full` store's
                spend its own; `billing` says which. You choose it on create and
                update, and changing it costs nothing. Always `api_only` on a test
                store. Two cases of earlier terms are different. Where the store
                holds add-ons, the tier follows its Restaurant balance and Full
                console add-ons (`wallet` and `full` come only from switching one
                on, and `api_only` only from the add-on ending): a create that asks
                for `wallet` or `full`, and an update that asks for a tier other
                than the one the store holds, are refused with
                `422 validation_failed` and `param: "access_tier"`; sending back the
                tier it holds is accepted. Where each restaurant pays its own Plan
                Listo, a live store cannot be `api_only`, because it would have no
                console to buy a plan from: a create or an update that asks for it
                is refused the same way.
            markup_cents (int): Your own markup on every delivery of this store, in cents. It is
                added to the delivery fee, split with the customer like the rest of
                the fee, and credited to your balance when the delivery is
                delivered. Writable on create and update.
            billing (StoreEventDataBilling): Whose balance pays this store's deliveries, read off `access_tier`
                so you never have to derive it: `partner` is yours, `store` is the
                store's own. Read-only. It is not who pays the store's plan, which
                is `plan.paid_by`.
            test (bool):
            created_at (datetime.datetime):
            plan (None | StoreEventDataPlanType0): The store's plan (Plan Listo, or another plan on an account with
                earlier terms), or `null` when the store needs no plan: a test
                store, or a live store created before Plan Listo existed, which
                keeps requesting couriers without one. It is also `null` when the
                store pays its own plan (every store of an account whose stores pay
                their own Plan Listo) and the restaurant has not bought one yet: the
                restaurant buys it in its own console, and there is nothing for you
                to pay or to reactivate. It is also `null` for the stores created by
                an account with no monthly fee (only in earlier terms), which need
                no plan. When it is an object every key is present, and the ones
                that do not apply are `null`. See
                [Plan and billing](https://docs.listo.delivery/en/guides/plan-and-billing).
            add_ons (None | StoreEventDataAddOnsType0): The store's paid add-ons, or `null` when the store has none. It is
                `null` where the plan already includes everything: see
                [What every store includes](https://docs.listo.delivery/en/guides/whats-included).
                It is an object only on the stores created by an account whose terms
                have add-ons: one created before December 22, 2026, or that agreed
                those terms in writing with Listo. When it is an object it has all
                five keys, each with every field. Switch them on and off with
                `PATCH /v1/stores/{id}`. `wallet` and `full_console` change the
                store's `access_tier` and are for live stores: on a test store they
                read `available: false`. See
                [Store add-ons](https://docs.listo.delivery/en/guides/store-add-ons).
            order_value_limits (StoreEventDataOrderValueLimits): The most an order may be worth at this store right now, per
                payment
                type. A request above it is refused with `order_value_over_cap`
                (prepaid and card) or `cash_over_cap` (cash). The limits can change
                without a `store.updated` event, for example during a special limit,
                so read them from the store when you need them. With
                [your own delivery rate](https://docs.listo.delivery/en/guides/quote-and-create#if-your-account-has-its-own-
                delivery-rate) and a fixed price, a quote, or a
                delivery created with no `quote_id`, whose order is worth more than
                the order value the rate's last price covers is refused on every
                payment type, whatever these say. A create that binds a quote is not
                refused for that.
            branch_of (None | str | Unset): When this store shares an account with other stores of yours, the
                `st_` id of the first of them (the one with the lowest id); `null`
                for that first store itself and for a store that is alone in its
                account. Stores that share an account share its menu, balance and
                owner login. You create one with `branch_of` on `POST /v1/stores`.
            customer_whatsapp_enabled (bool | Unset): Whether Listo sends this store's customers WhatsApp updates while a
                trip is under way, from Listo's own number. On an account on the
                December 22, 2026 terms (every account created from December 22, 2026,
                unless it agreed earlier terms in writing with Listo) it is `true` for every
                new store, and you turn it off or on for each store, at no cost, on
                the create or on the update. It is read when each message leaves, so
                a change also applies to the trips already on the way. With it
                `false` the customer still gets the drop-off code, on a delivery
                that asked for one, and the payment link of a `card` delivery, and
                your webhooks carry every status as before. On any other account it
                is read-only: on a store that holds add-ons it says whether the
                `customer_whatsapp` add-on is on, and on any other store it is
                always `true`. A restaurant that connected to you always reads
                `true`.
                 Example: True.
            menu_editable (bool | Unset): Whether this store is eligible for menu writes by its owner and its
                account: `POST /v1/stores/{id}/products` and `/product_updates`. It is
                true for a store of a restaurant account your integration created, and
                for one that connected to you whose owner turned on the setting that
                lets you edit its menu and stock and whose every branch is yours. It
                is false when the account also holds a venue that is not yours, when a
                connected restaurant's owner has not allowed it, or when the
                restaurant does not have the menu feature. It does not promise that a
                write is accepted: each write still checks your key (a read-only key is
                refused with `403 read_only_key`) and the register (a branch whose menu
                comes from its register, or a field the register owns, is refused with
                `menu_managed_by_register`). Reading the menu never needs it. A store
                whose owner changes the setting gets a `store.updated` event.
    """

    id: str
    external_id: None | str
    name: str
    phone: str
    street: str
    apt_unit: None | str
    lat: float | None
    lng: float | None
    pickup_notes: None | str
    timezone: str
    default_business_fee_share: int
    default_fee_split_mode: StoreEventDataDefaultFeeSplitMode
    default_fee_split_amount_cents: int | None
    access_tier: StoreEventDataAccessTier
    markup_cents: int
    billing: StoreEventDataBilling
    test: bool
    created_at: datetime.datetime
    plan: None | StoreEventDataPlanType0
    add_ons: None | StoreEventDataAddOnsType0
    order_value_limits: StoreEventDataOrderValueLimits
    branch_of: None | str | Unset = UNSET
    customer_whatsapp_enabled: bool | Unset = UNSET
    menu_editable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.store_event_data_add_ons_type_0 import StoreEventDataAddOnsType0
        from ..models.store_event_data_plan_type_0 import StoreEventDataPlanType0

        id = self.id

        external_id: None | str
        external_id = self.external_id

        name = self.name

        phone = self.phone

        street = self.street

        apt_unit: None | str
        apt_unit = self.apt_unit

        lat: float | None
        lat = self.lat

        lng: float | None
        lng = self.lng

        pickup_notes: None | str
        pickup_notes = self.pickup_notes

        timezone = self.timezone

        default_business_fee_share = self.default_business_fee_share

        default_fee_split_mode = self.default_fee_split_mode.value

        default_fee_split_amount_cents: int | None
        default_fee_split_amount_cents = self.default_fee_split_amount_cents

        access_tier = self.access_tier.value

        markup_cents = self.markup_cents

        billing = self.billing.value

        test = self.test

        created_at = self.created_at.isoformat()

        plan: dict[str, Any] | None
        if isinstance(self.plan, StoreEventDataPlanType0):
            plan = self.plan.to_dict()
        else:
            plan = self.plan

        add_ons: dict[str, Any] | None
        if isinstance(self.add_ons, StoreEventDataAddOnsType0):
            add_ons = self.add_ons.to_dict()
        else:
            add_ons = self.add_ons

        order_value_limits = self.order_value_limits.to_dict()

        branch_of: None | str | Unset
        if isinstance(self.branch_of, Unset):
            branch_of = UNSET
        else:
            branch_of = self.branch_of

        customer_whatsapp_enabled = self.customer_whatsapp_enabled

        menu_editable = self.menu_editable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "external_id": external_id,
                "name": name,
                "phone": phone,
                "street": street,
                "apt_unit": apt_unit,
                "lat": lat,
                "lng": lng,
                "pickup_notes": pickup_notes,
                "timezone": timezone,
                "default_business_fee_share": default_business_fee_share,
                "default_fee_split_mode": default_fee_split_mode,
                "default_fee_split_amount_cents": default_fee_split_amount_cents,
                "access_tier": access_tier,
                "markup_cents": markup_cents,
                "billing": billing,
                "test": test,
                "created_at": created_at,
                "plan": plan,
                "add_ons": add_ons,
                "order_value_limits": order_value_limits,
            }
        )
        if branch_of is not UNSET:
            field_dict["branch_of"] = branch_of
        if customer_whatsapp_enabled is not UNSET:
            field_dict["customer_whatsapp_enabled"] = customer_whatsapp_enabled
        if menu_editable is not UNSET:
            field_dict["menu_editable"] = menu_editable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.store_event_data_add_ons_type_0 import StoreEventDataAddOnsType0
        from ..models.store_event_data_order_value_limits import (
            StoreEventDataOrderValueLimits,
        )
        from ..models.store_event_data_plan_type_0 import StoreEventDataPlanType0

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_id = _parse_external_id(d.pop("external_id"))

        name = d.pop("name")

        phone = d.pop("phone")

        street = d.pop("street")

        def _parse_apt_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        apt_unit = _parse_apt_unit(d.pop("apt_unit"))

        def _parse_lat(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        lat = _parse_lat(d.pop("lat"))

        def _parse_lng(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        lng = _parse_lng(d.pop("lng"))

        def _parse_pickup_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pickup_notes = _parse_pickup_notes(d.pop("pickup_notes"))

        timezone = d.pop("timezone")

        default_business_fee_share = d.pop("default_business_fee_share")

        default_fee_split_mode = StoreEventDataDefaultFeeSplitMode(
            d.pop("default_fee_split_mode")
        )

        def _parse_default_fee_split_amount_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        default_fee_split_amount_cents = _parse_default_fee_split_amount_cents(
            d.pop("default_fee_split_amount_cents")
        )

        access_tier = StoreEventDataAccessTier(d.pop("access_tier"))

        markup_cents = d.pop("markup_cents")

        billing = StoreEventDataBilling(d.pop("billing"))

        test = d.pop("test")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_plan(data: object) -> None | StoreEventDataPlanType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                plan_type_0 = StoreEventDataPlanType0.from_dict(data)

                return plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StoreEventDataPlanType0, data)

        plan = _parse_plan(d.pop("plan"))

        def _parse_add_ons(data: object) -> None | StoreEventDataAddOnsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                add_ons_type_0 = StoreEventDataAddOnsType0.from_dict(data)

                return add_ons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StoreEventDataAddOnsType0, data)

        add_ons = _parse_add_ons(d.pop("add_ons"))

        order_value_limits = StoreEventDataOrderValueLimits.from_dict(
            d.pop("order_value_limits")
        )

        def _parse_branch_of(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_of = _parse_branch_of(d.pop("branch_of", UNSET))

        customer_whatsapp_enabled = d.pop("customer_whatsapp_enabled", UNSET)

        menu_editable = d.pop("menu_editable", UNSET)

        store_event_data = cls(
            id=id,
            external_id=external_id,
            name=name,
            phone=phone,
            street=street,
            apt_unit=apt_unit,
            lat=lat,
            lng=lng,
            pickup_notes=pickup_notes,
            timezone=timezone,
            default_business_fee_share=default_business_fee_share,
            default_fee_split_mode=default_fee_split_mode,
            default_fee_split_amount_cents=default_fee_split_amount_cents,
            access_tier=access_tier,
            markup_cents=markup_cents,
            billing=billing,
            test=test,
            created_at=created_at,
            plan=plan,
            add_ons=add_ons,
            order_value_limits=order_value_limits,
            branch_of=branch_of,
            customer_whatsapp_enabled=customer_whatsapp_enabled,
            menu_editable=menu_editable,
        )

        store_event_data.additional_properties = d
        return store_event_data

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
