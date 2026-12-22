import pytest

from src.queue import Queue
from src.stack import Stack


def test_stack_push_pop_peek():
    stack = Stack()
    assert stack.is_empty()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.peek() == 3
    assert len(stack) == 3
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.to_list() == [1]


def test_stack_empty_errors():
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


def test_queue_fifo_order():
    queue = Queue()
    queue.enqueue("first")
    queue.enqueue("second")
    queue.enqueue("third")
    assert queue.peek() == "first"
    assert queue.dequeue() == "first"
    assert queue.dequeue() == "second"
    assert len(queue) == 1
    assert queue.to_list() == ["third"]


def test_queue_empty_errors():
    queue = Queue()
    assert queue.is_empty()
    with pytest.raises(IndexError):
        queue.dequeue()
    with pytest.raises(IndexError):
        queue.peek()


def test_queue_many_items():
    queue = Queue(range(100))
    assert [queue.dequeue() for _ in range(100)] == list(range(100))
    assert queue.is_empty()
    queue.enqueue(101)
    assert queue.peek() == 101
