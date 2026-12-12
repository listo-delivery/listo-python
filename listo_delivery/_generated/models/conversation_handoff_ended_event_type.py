from enum import StrEnum


# A discriminator (an event's `type`) stays strict, because the generated union
# tells its members apart by which one accepts the value.
class ConversationHandoffEndedEventType(StrEnum):
    CONVERSATION_HANDOFF_ENDED = "conversation.handoff_ended"

    def __str__(self) -> str:
        return str(self.value)
