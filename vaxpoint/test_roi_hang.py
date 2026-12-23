"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục vaxpoint: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert q.roi_hang("C") is True
    q.enqueue("D")

    assert q.to_list() == ["A", "B", "D"]
    assert q.size() == 3
    assert q.peek() == "A"
    assert q.tail.value == "D"


def test_roi_khach_tiem_dau_hang():
    # HOAN_THIEN
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")

    assert q.roi_hang("A") is True
    assert q.size() == 1
    assert q.peek() == "B"
    assert q.dequeue() == "B"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
