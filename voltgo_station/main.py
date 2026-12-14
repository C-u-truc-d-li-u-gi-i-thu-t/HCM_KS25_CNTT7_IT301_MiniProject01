"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
            if chon == "0":
                print("Tạm biệt!")
                break
            if chon not in {str(i) for i in range(1, 11)}:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
            elif chon == "1":
                bs = input("Biển số: ")
                pin = input("Pin (%): ")
                hang, bs = tram.xe_den(bs, pin)
                ten_hang = "ưu tiên" if hang == "uu_tien" else "thường"
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")
            elif chon == "2":
                bs = tram.goi_xe()
                print(f"Mời xe {bs} vào trụ sạc." if bs else "Không có xe trong hàng chờ.")
            elif chon == "3":
                bs = input("Biển số: ")
                print(f"Đã cho xe {chuan_hoa_bien_so(bs)} rời hàng chờ." if tram.roi_hang(bs) else "Không tìm thấy xe trong hàng chờ.")
            elif chon == "4":
                uu_tien = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()
                print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")
            elif chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
            elif chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                print(f"Đã hủy lịch của {bs}." if lich.huy_lich(bs) else "Không tìm thấy lịch sạc.")
            elif chon == "7":
                bs = lich.hoan_tac()
                print(f"Đã hoàn tác thao tác của {bs}." if bs else "Không có thao tác để hoàn tác.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "8":
                bs = lich.lam_lai()
                print(f"Đã làm lại thao tác của {bs}." if bs else "Không có thao tác để làm lại.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "9":
                kwh = int(input("Số kWh: "))
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            else:
                cac_n = [int(x) for x in input("Nhập các giá trị n, cách nhau bởi dấu phẩy: ").split(",")]
                print("n | list pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for dong in do_goi_het(cac_n):
                    print(f"{dong[0]} | {dong[1]} | {dong[2]} | {dong[3]}")
        except (ValueError, IndexError) as loi:
            print(str(loi))
        except EOFError:
            print("Tạm biệt!")
            break
        print()


if __name__ == "__main__":
    main()
