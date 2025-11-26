from memory.memory_bank import MemoryBank


class ProgressAgent:
    """
    Tracks completed topics and weak areas using MemoryBank.
    """

    def __init__(self, user_id: str, memory_bank: MemoryBank):
        self.user_id = user_id
        self.memory_bank = memory_bank

    def update_progress(self, topic: str, status: str) -> dict:
        """
        status: "done" or "weak"
        """
        if status == "done":
            return self.memory_bank.update_user_memory(
                self.user_id,
                completed=[topic],
                weak=None
            )
        else:
            return self.memory_bank.update_user_memory(
                self.user_id,
                completed=None,
                weak=[topic]
            )

    def get_progress(self) -> dict:
        return self.memory_bank.get_user_memory(self.user_id)
