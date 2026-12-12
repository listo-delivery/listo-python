from enum import StrEnum


# The API adds enum values without a version bump, and a strict enum would turn
# one new value into a parse failure for the whole response. An unknown value
# comes back as a member carrying that exact string instead.
class HandoffEndedByType2Type1(StrEnum):
    ASSISTANT_SWITCHED_OFF = "assistant_switched_off"
    CLEARED_AUTOMATICALLY = "cleared_automatically"
    CUSTOMER_MOVED_ON = "customer_moved_on"
    HANDED_BACK = "handed_back"
    LIMIT_RAISED = "limit_raised"
    RESOLVED = "resolved"
    TIMED_OUT = "timed_out"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object):
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member
