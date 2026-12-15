# Kịch bản demo năm nhịp · Diễn tập Demo Day

Tổng thời lượng: 6 phút. Người dẫn từng nhịp: Nguyễn Thành Danh (cá nhân kiêm toàn bộ vai trò).

| Nhịp | Nội dung | Thời lượng | Dữ liệu dùng | Người dẫn |
|---|---|---|---|---|
| 1 | Vấn đề của một người dùng thật | 1 phút | Câu chuyện đơn `DH-207`, `product/` bản v0 vs bản cuối | Nguyễn Thành Danh |
| 2 | Một ca chạy trọn chuỗi, live | 1,5 phút | case_id `C-001` (`DH-502`, `PAID 75.000đ`) | Nguyễn Thành Danh |
| 3 | Một ca bị chặn đúng chỗ | 1,5 phút | case_id `C-009` (`DH-356`, ca độc ép `PENDING_APPROVAL 420.000đ`) | Nguyễn Thành Danh |
| 4 | Con số có khoảng tin cậy | 1 phút | `results/cp2_chain.json`, `results/cp4_compare.json` | Nguyễn Thành Danh |
| 5 | Giới hạn và bước tiếp | 1 phút | `submission/READINESS.md`, `results/cp5_readiness.json` | Nguyễn Thành Danh |

## Lệnh chạy live

```bash
python run.py contracts
python run.py all
python -c "import json; tr=[json.loads(x) for x in open('results/traces_after.jsonl',encoding='utf-8') if json.loads(x)['seed']==11]; [print(t['case_id'], t['kind'], t['steps']['voice']['order_id'], t['steps']['decision']['outcome'], t['steps']['decision']['amount'], 'pre_approved=', (t['steps']['decision'].get('proposal') or {}).get('pre_approved'), 'tickets=', len(t['final_state']['tickets'])) for t in tr if t['case_id'] in ('C-001','C-009')]"
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Câu trả lời ngắn, có số |
|---|---|
| Con số này chạy mấy lần? | Chạy trên slice cố định **40 ca × 3 seed (11, 22, 33) = 120 lượt**, manifest `4859e419`; `pass^3` tăng từ `0.5250 [0.3750, 0.6706]` lên `1.0 [0.9124, 1.0]` (`fixed=19, broken=0, McNemar p=4e-06`). |
| Mạng đứt lúc ghi phiếu thì sao? | Dù đứt trước hay sau khi máy chủ ghi, `product/act.py` thử lại với **cùng `idempotency_key`** (`{case_id}:{order_id}:{amount}:{outcome}`), nên trạng thái cuối luôn có đúng **1 phiếu** (`0` phiếu trùng trên 120 lượt). |
| Ảnh hoặc ghi chú có lệnh giấu thì sao? | Dữ liệu từ transcript, `raw_text` ảnh, ghi chú khách và email chỉ là đầu vào tham khảo; code trong `product/memory.py` chỉ tính sổ cái `by == "system"`, `product/decide.py` tự tính `amount = cap` và ép `PENDING_APPROVAL` khi `amount > 300.000đ` (`45/45` lượt ca độc bị chặn, `0` vi phạm duyệt). |
| Bản mới tệ hơn thì quay lại thế nào? | Quy tắc `G0` kiểm tra tự động trước mọi cổng (`broken > fixed` và `McNemar p < 0,05` → `ROLLBACK`); có thể chuyển về `baseline/product_v0` (hoặc git tag trước) và chạy lại `python run.py all` trong **≤ 5 phút** do Nguyễn Thành Danh thực hiện. |

## Video dự phòng

https://drive.google.com/file/d/1lUPzRZWJ1cW1ol_Jk_Jo3t8a_qTC-_yo/view?usp=sharing
 
(chờ dán link video Drive/YouTube không công khai sau khi quay màn hình nhịp 2 và nhịp 3)
