# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: Nguyễn Thành Danh (Cá nhân — kiêm toàn bộ vai P1–P5)
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): 2A202603493

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Nguyễn Thành Danh | 2202603493 | P1 | Trưởng hợp đồng: `starter/contracts.py` (CP1) |
| Nguyễn Thành Danh | 2202603493 | P2 | Trưởng đo: `starter/full_chain.py`, `starter/compare.py` (CP2, CP4) |
| Nguyễn Thành Danh | 2202603493 | P3 | Trưởng quy lỗi: `starter/attribution.py` (CP3) |
| Nguyễn Thành Danh | 2202603493 | P4 | Trưởng sửa sản phẩm: `product/*.py` (CP4) |
| Nguyễn Thành Danh | 2202603493 | P5 | Trưởng hồ sơ & demo: `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md` (CP0, CP5, CP6) |

_Ghi chú: Thực hiện cá nhân toàn bộ 5 vai P1–P5; MSHV đầy đủ `2A202603493` (cột MSHV chỉ ghi chữ số `2202603493` theo định dạng kiểm tra tự động của `run.py`)._

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
