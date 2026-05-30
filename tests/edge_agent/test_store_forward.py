from contextlib import contextmanager

import src.edge_agent.store_forward as store_forward_module
from src.edge_agent.store_forward import FileQueue


def test_file_queue_fifo_with_two_items(tmp_path):
    queue_path = tmp_path / "edge_queue_test.jsonl"
    queue = FileQueue(str(queue_path))

    queue.enqueue({"k": 1})
    queue.enqueue({"k": 2})

    first = queue.dequeue()
    second = queue.dequeue()

    assert first == {"k": 1}
    assert second == {"k": 2}


def test_file_queue_dequeue_empty_returns_none(tmp_path):
    queue_path = tmp_path / "edge_queue_test.jsonl"
    queue = FileQueue(str(queue_path))

    assert queue.dequeue() is None


def test_file_queue_corrupt_first_line_returns_none_and_preserves_following(tmp_path):
    queue_path = tmp_path / "edge_queue_test.jsonl"
    queue_path.write_text('{"k":\n{"k": 2}\n', encoding="utf-8")
    queue = FileQueue(str(queue_path))

    assert queue.dequeue() is None
    assert queue.dequeue() == {"k": 2}
    assert queue.dequeue() is None


def test_enqueue_and_dequeue_both_use_lock(tmp_path, monkeypatch):
    queue = FileQueue(str(tmp_path / "edge_queue_test.jsonl"))
    calls = {"count": 0}
    original_lock = store_forward_module._lock_file

    @contextmanager
    def counting_lock(lock_file):
        calls["count"] += 1
        with original_lock(lock_file):
            yield

    monkeypatch.setattr(store_forward_module, "_lock_file", counting_lock)

    queue.enqueue({"k": 1})
    _ = queue.dequeue()

    assert calls["count"] >= 2
