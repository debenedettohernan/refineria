from pathlib import Path

from src.edge_agent.store_forward import FileQueue


def test_file_queue_enqueue_dequeue_roundtrip():
    queue_path = Path("work/edge_queue_test.jsonl")
    if queue_path.exists():
        queue_path.unlink()

    queue = FileQueue("work/edge_queue_test.jsonl")
    queue.enqueue({"k": 1})
    item = queue.dequeue()

    assert item is not None
    assert item["k"] == 1

    if queue_path.exists():
        queue_path.unlink()
