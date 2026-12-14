"""Kiểm thử bổ sung cấu trúc dữ liệu và lịch sạc, gồm các trường hợp biên."""
import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_cap_nhat_head_tail():
    q = LinkedQueue()
    assert q.is_empty()
    assert q.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.peek()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()

    q.enqueue("A")
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() and q.head is None and q.tail is None
    q.enqueue("B")
    assert q.to_list() == ["B"]


def test_queue_roi_phan_tu_dau_cuoi_va_gia_tri_trung():
    q = LinkedQueue()
    for value in ("A", "B", "A", "C"):
        q.enqueue(value)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A", "C"]
    assert q.roi_hang("C") is True
    assert q.tail.value == "A"
    assert q.roi_hang("missing") is False
    assert q.roi_hang("B") is True
    assert q.roi_hang("A") is True
    assert q.is_empty() and q.head is None and q.tail is None


def test_stack_rong_clear_va_tai_su_dung():
    stack = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.peek()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()
    stack.push(1)
    stack.push(2)
    stack.clear()
    assert stack.size() == 0 and stack.is_empty()
    stack.push(3)
    assert stack.pop() == 3


def test_lich_tu_choi_lich_trung_khong_ghi_lich_su():
    lich = LichSac()
    lich.dat_lich("A")
    kich_thuoc_lich_su = lich._lich_su.size()
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("A")
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == kich_thuoc_lich_su


def test_lich_undo_redo_huy_giu_dung_vi_tri():
    lich = LichSac()
    for bien_so in ("A", "B", "C"):
        lich.dat_lich(bien_so)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]


def test_lich_thao_tac_moi_xoa_nhanh_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    assert lich.hoan_tac() == "A"
    lich.dat_lich("B")
    assert lich.ds_lich == ["B"]
    assert lich.lam_lai() is None


def test_lich_undo_redo_rong_va_huy_khong_tim_thay():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("missing") is False
    assert lich.ds_lich == []
    assert lich._lich_su.is_empty() and lich._lam_lai.is_empty()
