import time
import pytest

from chong_thung import BoxStack


def test_empty_stack():
    stack = BoxStack()
    assert stack.is_empty() is True
    assert stack.size() == 0
    with pytest.raises(IndexError, match="^ngăn xếp rỗng$"):
        stack.pop()
    with pytest.raises(IndexError, match="^ngăn xếp rỗng$"):
        stack.peek()


def test_single_box():
    stack = BoxStack()
    stack.push("TH01")
    assert stack.is_empty() is False
    assert stack.size() == 1
    assert stack.peek() == "TH01"
    assert stack.pop() == "TH01"
    assert stack.is_empty() is True
    assert stack.size() == 0


def test_lifo_push_after_pop_and_double_peek():
    stack = BoxStack()
    for box in ("TH01", "TH02", "TH03"):
        stack.push(box)

    assert stack.peek() == "TH03"
    assert stack.peek() == "TH03"
    assert stack.size() == 3

    assert stack.pop() == "TH03"
    stack.push("TH04")
    assert stack.peek() == "TH04"
    assert stack.size() == 3

    assert stack.pop() == "TH04"
    assert stack.pop() == "TH02"
    assert stack.pop() == "TH01"
    assert stack.is_empty() is True


def test_pop_100k_under_half_second():
    stack = BoxStack()
    for i in range(100_000):
        stack.push(i)

    start = time.perf_counter()
    first = stack.pop()
    last = first
    while not stack.is_empty():
        last = stack.pop()
    elapsed = time.perf_counter() - start

    assert first == 99_999
    assert last == 0
    assert stack.is_empty() is True
    assert elapsed < 0.5
