# Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door

> **Nhóm chuyên môn:** Chiến lược CEO, Quản trị & Khởi nghiệp | **Kho độc lập:** `vbc-official/ceo-time-audit-decision-matrix` | **Giấy phép:** MIT

Giải phóng 10-15 giờ mỗi tuần cho CEO thông qua kiểm toán lịch làm việc thực tế, phân loại việc theo Ma trận Giá trị - Năng lượng (DRIP) và áp dụng khung ra quyết định Cửa 1 chiều / Cửa 2 chiều của Jeff Bezos để tăng tốc độ tổ chức.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- CEO làm việc 60-70 giờ/tuần nhưng cuối tuần nhìn lại thấy toàn xử lý việc lặt vặt, không có thời gian cho chiến lược và khách hàng lớn.
- Tổ chức ra quyết định quá chậm vì mọi vấn đề đều phải chờ CEO phân tích kỹ lưỡng như nhau.
- CEO rơi vào trạng thái kiệt sức (Burnout), mất tập trung vì bị ngắt quãng liên tục bởi tin nhắn và cuộc họp.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ceo-time-audit-decision-matrix` để thực hiện: Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm toán thời gian CEO và áp dụng khung ra quyết định 1-way / 2-way door."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Khung kiểm toán thời gian và Ma trận DRIP (Delegate - Replace - Invest - Produce) của Dan Martell.
- Khung ra quyết định Cửa 1 chiều / Cửa 2 chiều (Type 1 vs Type 2 Decisions - Jeff Bezos / Amazon Leadership Principles).
- Nguyên tắc quản trị năng lượng và phân khối thời gian sâu (Deep Work / Time Blocking).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Nhật ký lịch làm việc 2 tuần gần nhất** | Toàn bộ các cuộc họp, đầu việc CEO đã dành thời gian trong 10-14 ngày vừa qua. |
| **Danh sách các quyết định đang tồn đọng** | Các đề xuất từ phòng ban đang nằm chờ trên bàn CEO. |
| **Đội ngũ hỗ trợ hiện có** | Trợ lý điều hành (EA), các trưởng phòng/C-level có thể tiếp nhận việc bàn giao. |
| **Giá trị giờ công mục tiêu của CEO** | Ước lượng giá trị mỗi giờ của CEO (ví dụ theo mục tiêu lợi nhuận / 2.000 giờ làm việc năm). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nhật ký lịch làm việc 2 tuần gần nhất": "<Toàn bộ các cuộc họp, đầu việc CEO đã dành thời >",
  "Danh sách các quyết định đang tồn đọng": "<Các đề xuất từ phòng ban đang nằm chờ trên bàn C>",
  "Đội ngũ hỗ trợ hiện có": "<Trợ lý điều hành (EA), các trưởng phòng/C-level >",
  "Giá trị giờ công mục tiêu của CEO": "<Ước lượng giá trị mỗi giờ của CEO (ví dụ theo mụ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm toán thời gian 14 ngày và gắn thẻ Ma trận DRIP
  - Liệt kê toàn bộ đầu việc trong 2 tuần qua theo từng khung 30 phút và phân loại vào 4 ô: Delegate (Việc giá trị thấp, không thích -> Giao ngay), Replace (Việc giá trị thấp, nhưng thích -> Thay thế dần), Invest (Việc giá trị cao, chưa thích/cần học -> Đầu tư thời gian), Produce (Việc giá trị cao nhất & tạo năng lượng -> Dồn toàn lực).
  - Tính tỷ lệ % thời gian CEO đang dành cho nhóm Produce (mục tiêu phải đạt >= 50-60%).

### Bước 2: Phân loại quyết định theo Khung Cửa 1 chiều / Cửa 2 chiều
  - Type 1 (Cửa 1 chiều - Không thể đảo ngược hoặc sửa sai cực đắt: M&A, vay nợ lớn, sa thải C-level, đổi mô hình lõi): Đích thân CEO quyết định chậm, chắc, đủ dữ liệu.
  - Type 2 (Cửa 2 chiều - Có thể sửa sai nhanh nếu chọn nhầm: thử nghiệm chiến dịch ads, đổi giao diện web, quy trình nội bộ nhỏ): Giao thẳng cho cấp dưới tự quyết nhanh khi có 70% thông tin.

### Bước 3: Thiết kế lại Lịch tuần lý tưởng (Ideal Week & Time Blocking)
  - Khóa cứng ít nhất 2-3 khối Deep Work (mỗi khối 90-120 phút vào buổi sáng) để làm chiến lược, viết tài liệu hoặc gặp khách hàng lớn; tắt hoàn toàn thông báo chat trong giờ này.
  - Gom toàn bộ các cuộc họp ngắn (1-on-1, duyệt việc) vào các khung giờ cố định trong ngày hoặc các ngày cố định trong tuần (Meeting Batching).

### Bước 4: Xây dựng cơ chế Trợ lý / Bộ lọc đầu vào (Gatekeeping)
  - Thiết lập quy tắc gửi đề xuất 1 trang (1-Page Memo) cho mọi quyết định trình CEO: phải nêu rõ Bối cảnh, 3 Phương án, Phương án đề xuất và Lý do (cấm hỏi sếp câu mở 'việc này làm sao ạ').
  - Bàn giao việc quản lý lịch, lọc email và nhắc việc lặp lại cho Trợ lý hoặc công cụ tự động.

### Bước 5: Đánh giá lại hàng tháng để chống tái phát ôm đồm
  - Cuối mỗi tháng kiểm tra lại xem có đầu việc nào đã bàn giao nhưng bị 'đẩy ngược' về lại bàn CEO hay không.
  - Liên tục nâng chuẩn giá trị giờ công của CEO theo đà tăng trưởng của doanh nghiệp.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc 70% thông tin của Jeff Bezos: Với quyết định Cửa 2 chiều (Type 2), hãy ra quyết định ngay khi có khoảng 70% thông tin; nếu đợi đủ 90% thường đã quá muộn.
- Công thức Mua lại thời gian (Buyback Rate): Nếu một việc có thể thuê người làm tốt tương đương với chi phí thấp hơn 1/4 giá trị giờ công của CEO, bắt buộc phải giao việc.
- Tỷ lệ vàng lịch tuần CEO: Tối thiểu 50% thời gian cho Chiến lược, Khách hàng trọng điểm và Nhân tài (Produce); tối đa 20% cho họp hành sự vụ.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đối xử với mọi quyết định Cửa 2 chiều như Cửa 1 chiều, bắt phòng ban làm báo cáo dày đặc và họp 3 vòng chỉ để duyệt một thay đổi nhỏ.
- [!] Kiểm toán thời gian xong nhưng không dám giao việc vì suy nghĩ 'mình làm 15 phút là xong, chỉ người khác mất cả tiếng'.
- [!] Để lịch họp bị vỡ vụn thành các khoảng trống 30 phút rải rác cả ngày khiến không làm được việc sâu.

### Checklist đầu ra bắt buộc
- [ ] Bảng Kiểm toán thời gian 14 ngày phân loại theo 4 nhóm Ma trận DRIP.
- [ ] Danh mục phân quyền quyết định Type 1 (CEO giữ) và Type 2 (Ủy quyền cấp dưới).
- [ ] Mẫu Lịch tuần lý tưởng (Ideal Week) với các khối Deep Work được khóa cứng.
- [ ] Mẫu Đề xuất 1-Page Memo chuẩn hóa cho nhân sự khi trình CEO phê duyệt.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ceo-time-audit-decision-matrix.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ceo-time-audit-decision-matrix` (Windows) hoặc `~/.gemini/config/plugins/ceo-time-audit-decision-matrix` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ceo-time-audit-decision-matrix/` vào `.agents/skills/ceo-time-audit-decision-matrix` hoặc `.claude/skills/ceo-time-audit-decision-matrix`.

### Cấu trúc tệp trong Repository
```text
ceo-time-audit-decision-matrix/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ceo-time-audit-decision-matrix/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
