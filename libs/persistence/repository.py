from __future__ import annotations

from uuid import UUID

from libs.core_models.python import Message, Thread


class InMemoryRepository:
    def __init__(self) -> None:
        self.threads: dict[UUID, Thread] = {}
        self.messages: dict[UUID, Message] = {}

    def save_thread(self, thread: Thread) -> Thread:
        self.threads[thread.thread_id] = thread
        return thread

    def save_message(self, message: Message) -> Message:
        self.messages[message.message_id] = message
        return message

    def get_thread(self, thread_id: UUID) -> Thread | None:
        return self.threads.get(thread_id)

    def list_messages_for_thread(self, thread_id: UUID) -> list[Message]:
        return [message for message in self.messages.values() if message.thread_id == thread_id]
