# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên: Thân Văn Minh Tuyến**
- **Lớp: CNTT4**
- **Link repository:[github.com/monter182007-debug/HN-K25-CNTT4_CTDL-GT_H01](https://github.com/monter182007-debug/HN-K25-CNTT4_CTDL-GT_H01) **
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:[share.gemini.google/Rsr4CoqqAzqQ](https://share.gemini.google/Rsr4CoqqAzqQ)**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS C:\Users\admin\Downloads\starter-kit\vaxpoint> python -m pytest -q test_roi_hang.py
..                                                                                                                              [100%]
2 passed in 0.06s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
--- PHA 1 ---
ĐẠT        4.2 LinkedQueue: enqueue, dequeue, size
ĐẠT        4.3 LichTiem: huy_tiem rồi hoan_tac
ĐẠT        4.3 LichTiem: dat_tiem rồi hoan_tac
ĐẠT        4.4 LichTiem: ví dụ trong đề (làm lại, hoàn tác sau khi làm lại, thao tác mới)
ĐẠT        4.4 LichTiem: hoàn tác, làm lại xen kẽ với thao tác huỷ
True
ĐẠT        4.5.a tong_lieu
ĐẠT        4.5.b la_doi_xung với 2 mã ví dụ (chưa thử mã độ dài chẵn: tự thử theo đề)
--- PHA 2 ---
ĐẠT        4.6 roi_hang: khách tiêm ở giữa hàng (các trường hợp biên: chạy kiem_chung.py)
```

| **Trường hợp**                                                | **Đúng/Sai so với Mục 4.6** | **Nếu Sai: chỗ sai** |
| ---------------------------------------------------------------------- | ------------------------------------- | ---------------------------- |
| TH1. Hàng rỗng                                                       | Đúng                                | —                           |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       | Đúng                                | —                           |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng                                | —                           |
| TH4. Mã tiêm chủng không có trong hàng                           | Đúng                                | —                           |

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                        |
| ------------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | **O**(**n**)     | Trong trường hợp xấu nhất phải duyệt tuần tự từ`head`đến hết hàng đợi có**n**phần tử.          |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | **O**(**1**)     | Chỉ cần đổi vài con trỏ liên kết (và cập nhật`head`/`tail`/`_size`nếu cần) trong thời gian hằng số. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp của `roi_hang` vẫn là **$O(n)$** vì ta vẫn phải duyệt tối đa **$n$** phần tử để tìm node có `value`. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn (đặc biệt khi đã có con trỏ tới node), không làm giảm chi phí tìm kiếm.
