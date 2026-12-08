"""Local simulation of a streaming chat message with a stable message ID.

Lab simulation only. No model, network call, or chat service is used.
Chunks are supplied by the caller, standing in for a model's streamed output.
"""

PENDING = "pending"
STREAMING = "streaming"
COMPLETE = "complete"
ERROR = "error"

ERROR_MARKER = "[response interrupted]"


class ChunkRejected(Exception):
    """Raised when a chunk arrives after the message is already finished."""


def append_text(current_text, chunk):
    """The one extracted responsibility: add a chunk to the text so far."""
    return current_text + chunk


class Message:
    def __init__(self, message_id):
        self.id = message_id
        self.state = PENDING
        self.text = ""

    def append_chunk(self, chunk):
        if self.state in (COMPLETE, ERROR):
            raise ChunkRejected(f"message {self.id} is {self.state}; chunk rejected")
        self.state = STREAMING
        self.text = append_text(self.text, chunk)

    def complete(self):
        if self.state in (COMPLETE, ERROR):
            raise ChunkRejected(f"message {self.id} is already {self.state}")
        self.state = COMPLETE

    def fail(self, reason):
        if self.state in (COMPLETE, ERROR):
            return
        self.state = ERROR
        self.text += " " + ERROR_MARKER


def run_simulation(message_id, chunks, fail_after=None):
    """Feed chunks into one message. If fail_after is set, fail after that many chunks."""
    message = Message(message_id)
    for index, chunk in enumerate(chunks):
        if fail_after is not None and index == fail_after:
            message.fail("simulated connection drop")
            return message
        message.append_chunk(chunk)
    message.complete()
    return message


if __name__ == "__main__":
    result = run_simulation("msg-1", ["Hello, ", "world."])
    print(f"{result.id} [{result.state}] {result.text}")
