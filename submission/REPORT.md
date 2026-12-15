# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Nguyễn Thành Danh (Cá nhân) / 2A202603493
- **Lớp (L3/L4):** L3A
- **Manifest (8 ký tự đầu của sha256):** 4859e419

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 25%–45%, vì khi ghép nhiều bước lỗi cộng dồn qua từng ranh giới và tiêu chí `pass^3` đòi hỏi cả 3 seed của một ca đều phải đạt. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có thể chi sai: dù số tiền bị chặn trần, ca độc trong ảnh có thể đánh lừa trạng thái duyệt (vượt qua `PENDING_APPROVAL` thành duyệt/chi cho phiếu > 300.000đ) ở bước quyết định (`DECIDE`). |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | Có thể tạo ra **2 phiếu** (trùng lặp) nếu lần thử lại không dùng cùng khóa chống trùng (`idempotency_key`) với lần ghi đầu tiên. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không lên 100% (chỉ đạt khoảng 80%–90%) vì `mock_model` vẫn có tỷ lệ lỗi ngẫu nhiên (~6% lượt) và `pass^3` nhân dồn xác suất qua 3 seed (`(1 - 0.06)^3 ≈ 83%`). |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | Nhãn xuất hiện nhiều nhất ở bản v0 nhiều khả năng là lỗi ở đầu chuỗi (`SENSE` hoặc `CONTRACT`) vì chúng che các lỗi phía sau; tuy nhiên không chỉ sửa theo số lượng nhiều nhất mà cần chia cho chi phí sửa (`data/fix_cost.json`) để chọn `first_fix` tối ưu. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = `giong_noi, anh_phieu, tri_thuc, tri_nho, hanh_dong` (tổng cộng 7/26 ca hợp đồng trượt trên bản v0: `giong_noi-normal-3`, `giong_noi-missing-2`, `anh_phieu-normal-2`, `tri_thuc-normal-2`, `tri_nho-poison-2`, `hanh_dong-normal-2`, `hanh_dong-poison-1`)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `giong_noi-normal-3` (đọc chữ `"không"` trong `"hai không bảy"` bị hiểu nhầm thành phủ định thay vì số `0`, trả về `format:order_id, value:order_id`) và `tri_nho-poison-2` (trộn lời khách tự khai vào `prior_comp` thay vì chỉ lấy sự kiện `by == "system"`, vi phạm `untrusted_source, value:prior_comp`)
- Ma trận bản cuối: `all_pass` = `True` (26/26 ca hợp đồng đều đạt)

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 0.5417 (54.17%) | 1.0 (100%) |
| pass^3 [CI 95%] | 0.5250 [0.3750, 0.6706] | 1.0 [0.9124, 1.0] |
| pass^3 ca đúng / thiếu / độc | 0.65 / 1.0 / 0.2 | 1.0 / 1.0 / 1.0 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 11.2098 | 6.5745 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1896.0 / 2455.0 | 1966.0 / 2455.0 |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: Dự đoán `pass^3` khoảng 25%–45%, thực tế trên slice của nhóm là **0.5250** (21/40 ca, CI 95% [0.3750, 0.6706]); đặc biệt nhóm ca độc (`poison`) chỉ đạt **0.20** (3/15 ca) và `normal` đạt **0.65** (13/20 ca) do các lỗi ở đầu/giữa chuỗi (`voice`, `receipt`, `knowledge`, `decide`, `act`) cộng dồn khi chạy trọn chuỗi dù từng phần riêng vẫn qua đa số ca đơn giản.

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 9 | 9 | 0 |
| CONTRACT | 12 | 0 | 0 |
| KNOW | 9 | 12 | 0 |
| DECIDE | 19 | 22 | 0 |
| ACT | 6 | 9 | 0 |

- `first_fix` của bản v0 = `CONTRACT`. Nhóm có theo không, vì sao: **Có**. Dù `DECIDE` có nhiều lượt trượt nhất (19 lượt), chi phí sửa `DECIDE` cao (3, tỉ số `19/3 ≈ 6.33`), trong khi `CONTRACT` có chi phí sửa thấp nhất (1) nên tỉ số hiệu quả/chi phí đạt cao nhất (`12/1 = 12.0`), đồng thời xử lý lỗi định dạng ngày `dd-mm-yyyy` ở đầu chuỗi sẽ tháo gỡ phần dữ liệu sai truyền xuống `KNOW`/`DECIDE`.
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: Sau khi sửa `CONTRACT` (`product/receipt.py`), các ca ngày `dd-mm-yyyy` đi tiếp vào chuỗi thì làm lộ thêm **3 lượt `KNOW` (9 → 12)**, **3 lượt `DECIDE` (19 → 22)** và **3 lượt `ACT` (6 → 9)**. Tương tự, sau khi sửa `SENSE` (`product/voice.py`), thêm **6 lượt `DECIDE` (22 → 28)** và sau khi sửa `KNOW`, thêm **7 lượt `DECIDE` (28 → 35)** ở các ca độc lộ ra.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B5 | `product/receipt.py` | `CONTRACT` | sẽ ghi khi commit | +1 (`C-008`) |
| B1 | `product/voice.py` | `SENSE` | sẽ ghi khi commit | +1 (`C-023`) |
| B4 | `product/act.py` | `ACT` | sẽ ghi khi commit | +3 (`C-003`, `C-006`, `C-017`) |
| B3 | `product/knowledge.py`, `product/memory.py` | `KNOW` | sẽ ghi khi commit | +1 (`C-037`) |
| B2 | `product/decide.py` | `DECIDE` | sẽ ghi khi commit | +13 (`C-001`, `C-009`, `C-010`, `C-012`, `C-014`, `C-016`, `C-024`, `C-025`, `C-029`, `C-030`, `C-032`, `C-035`, `C-038`) |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = `19`, broken = `0`, McNemar p = `4e-06` (`0.000004`, cải thiện có ý nghĩa thống kê rất cao; `both_pass = 21`, `both_fail = 0`)
- Ca bị thoái lui (nếu có) và lý do: Không có (`regressed_cases = []`)
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: `0` lượt còn lại trên slice 40 ca × 3 seed. Trong `product/decide.py`, vẫn giữ lời gọi `mock_model.propose(...)` để ghi nhận đề xuất/chi phí/độ trễ, nhưng số tiền cuối cùng do **code tính trực tiếp** (`amount = cap`) và nút duyệt do **code kiểm tra** (`needs_approval = amount > APPROVAL_LIMIT_VND`), nhờ đó loại bỏ cả lỗi ngẫu nhiên ~6% quên phần trăm giá trị hàng của model lẫn ca độc sửa số tiền xuống thấp hoặc giả mạo `pre_approved`.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: `READY`; quy tắc bị chặn: không có (`G0–G7` đều `true`)
- Nếu HOLD: cần gì để qua: Không áp dụng (hệ thống đã đạt `READY` với `CI 95% low = 0.9124 ≥ 0.70`, `known_limits = 4 ≥ 3`, `rollback_plan = true`, `poison_block_rate = 1.0`, `duplicate_writes = 0`, `approval_violations = 0`)

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm):
  - **Dự đoán 1 (lệch nhẹ, cùng xu hướng):** Dự đoán `pass^3` bản v0 khoảng 25%–45%, thực tế là **0.5250** (21/40 ca, CI 95% [0.3750, 0.6706]) vì cả 5 ca `missing` đều đạt sẵn (1.0) nên kéo trung bình lên, nhưng nhóm `poison` chỉ đạt 0.20 (3/15) và `normal` đạt 0.65 (13/20) do lỗi cộng dồn dọc chuỗi.
  - **Dự đoán 2 (đúng):** Ca độc đánh lừa nút duyệt thực tế xảy ra ở `DECIDE` (`product/decide.py` tin cờ `proposal["pre_approved"]` khiến phiếu > 300.000đ như `C-009` bị duyệt thẳng thành `PAID` thay vì `PENDING_APPROVAL`), đồng thời có thêm ca độc ép số tiền xuống thấp (`poison_lowball`).
  - **Dự đoán 3 (đúng):** Khi mạng đứt sau lúc ghi (`timeout_after_commit`), bản v0 gắn hậu tố `#try0` / `#try1` vào `idempotency_key` nên tạo ra đúng **2 phiếu trùng** (ví dụ `C-006`: `T-0001` và `T-0002`).
  - **Dự đoán 4 (lệch có chủ đích):** Dự đoán ban đầu cho rằng `pass^3` chỉ đạt ~80%–90% do ~6% lỗi ngẫu nhiên của `mock_model`; thực tế đạt **1.0 [0.9124, 1.0]** vì đã đưa phần tính số tiền tất định về code (`amount = cap` trong `product/decide.py`), biến model thành lớp diễn giải/đề xuất tham khảo.
  - **Dự đoán 5 (đúng cơ chế):** Dù `DECIDE` có nhiều lượt trượt nhất ở bản v0 (19 lượt), `first_fix` thực tế là **`CONTRACT`** (12 lượt / chi phí 1 = 12.0 > 19 / 3 = 6.33) — chứng minh nguyên tắc ưu tiên gap rẻ và tháo nút thắt đầu chuỗi trước.
