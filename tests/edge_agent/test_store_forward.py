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
