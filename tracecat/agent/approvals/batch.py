"""Identity of one approval pause."""

import uuid
from collections.abc import Iterable


def approval_batch_id(run_id: uuid.UUID, tool_call_ids: Iterable[str]) -> uuid.UUID:
    """Derive the batch id from the paused run and its pause's tool call ids.

    Callers must pass the same set: the pause's approval items, or the rows
    persisted for them.
    """
    # Prefixed so it never equals the continuation stream id derived from the same run.
    ids = ",".join(sorted(set(tool_call_ids)))
    return uuid.uuid5(run_id, f"approval-batch:{ids}")
