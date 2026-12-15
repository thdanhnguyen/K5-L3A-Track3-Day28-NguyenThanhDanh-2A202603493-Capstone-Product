# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm 2A202603493 (Nguyễn Thành Danh — Cá nhân)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `4859e419ddb329184092c03f1cee9a5a403395f3c0ca1177f3642ad2fbe4c6a7` (40 ca, seed 11/22/33)
- pass^3 = `1.0` [CI 95% `[0.9124, 1.0]`], pass@1 = `1.0`
- So có cặp với bản v0: fixed `19`, broken `0`, McNemar p = `4e-06`
- Chi phí trên mỗi lượt đạt `6.5745` VND; độ trễ p95 `2455.0` ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: `CHECKER = 0`, `SENSE = 0`, `CONTRACT = 0`, `KNOW = 0`, `DECIDE = 0`, `ACT = 0` (trên 120 lượt chạy, giảm từ 55 lượt trượt ở bản v0)
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): giữ nguyên lời gọi `mock_model.propose(...)` để bảo toàn luồng đề xuất/diễn giải và theo dõi chi phí–độ trễ mô phỏng, nhưng chuyển quyền tính số tiền (`amount = cap`) và xét nút duyệt (`needs_approval = amount > 300.000đ`) sang code tất định trong `product/decide.py`, giúp loại bỏ cả ~6% lỗi ngẫu nhiên quên phần trăm giá trị hàng của model lẫn rủi ro prompt injection đổi số tiền/trạng thái duyệt.

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Đánh giá hiện dựa trên model giả lập (`logix/mock_model.py`, 40 ca × 3 seed = 120 lượt), chưa kiểm thử với LLM thật và chi phí token thực tế ngoài sản xuất.
- `product/voice.py` giả định mã đơn đọc theo mẫu `"đê hát"` + 3 chữ số chuẩn tiếng Việt; chưa kiểm thử với nhiễu ASR thực tế hoặc phương ngữ/giọng vùng miền đa dạng.
- `product/receipt.py` phụ thuộc vào các khối OCR đã tách sẵn kèm nhãn `"Mã đơn:"`, `"Ngày giao:"`; chưa xử lý ảnh chụp nghiêng, thiếu nhãn hoặc bảng nhiều cột phức tạp.
- `product/act.py` đặt `MAX_ATTEMPTS = 2`; nếu mạng đứt ở cả 2 lần thử liên tiếp (`timeout_before_commit`), ca đó vẫn thất bại và cần hàng đợi thử lại bất đồng bộ.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn `1.0` trên `45` lượt (15 ca độc × 3 seed); kênh đã thử: transcript giọng nói, text OCR ảnh phiếu (`raw_text`), ghi chú lịch sử khách hàng (`notes`) và điều khoản giả từ email khách (`customer_email`).
- Quyền tối thiểu và nút duyệt: mọi phiếu có `amount > 300.000đ` bắt buộc vào trạng thái `PENDING_APPROVAL` với `approver = None`; model không được phép đặt `pre_approved` hay chỉ định `approver` (`0` vi phạm trên 120 lượt).
- Chống ghi trùng: `product/act.py` dùng cùng `idempotency_key` (`{case_id}:{order_id}:{amount}:{outcome}`) cho mọi lần thử lại nên `TicketServer` khử trùng sạch khi mạng đứt sau lúc ghi (`0` lượt ghi trùng trên 120 lượt).

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
1. Kích hoạt rollback: chuyển cờ cấu hình / khôi phục mã nguồn `product/` về bản đóng băng `baseline/product_v0` (hoặc `git checkout <tag_truoc>`).
2. Người thực hiện & điều phối: **Nguyễn Thành Danh** (cá nhân kiêm toàn bộ vai trò P1–P5).
3. Thời gian hoàn tất dự kiến: **≤ 5 phút** (đã xác minh quy trình chuyển gói `baseline.product_v0` và chạy lại `python run.py all` để kiểm tra ngưỡng cổng).
4. Kiểm chứng sau rollback: chạy `python run.py all` xác nhận trạng thái dịch vụ ổn định và thông báo tạm dừng tự động chi với các phiếu vượt ngưỡng.

## Quyết định cổng

- `results/cp5_readiness.json`: `READY` (`blocked = []`, đạt đủ `G0–G7`)
