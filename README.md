# Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng

> **Nhóm chuyên môn:** Hợp đồng B2B & Hành chính Nghị định 30/2020 | **Kho độc lập:** `vbc-official/ctr-contract-addendum-amendment` | **Giấy phép:** MIT

Soạn thảo Phụ lục sửa đổi, bổ sung hợp đồng (Contract Addendum/Amendment) nhằm điều chỉnh đơn giá, thay đổi phạm vi công việc, gia hạn thời gian thực hiện/hiệu lực hợp đồng mà vẫn giữ nguyên tính pháp lý liên tục của hợp đồng gốc.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Hai bên thỏa thuận gia hạn thời hạn hợp đồng (thuê văn phòng, dịch vụ bảo trì, đại lý) thêm 1-2 năm.
- Điều chỉnh đơn giá hàng hóa/dịch vụ do biến động thị trường hoặc bổ sung thêm hạng mục phát sinh (Change Request).
- Gia hạn tiến độ giao hàng/nghiệm thu dự án để tránh phát sinh phạt chậm tiến độ.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ctr-contract-addendum-amendment` để thực hiện: Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Soạn thảo Phụ lục điều chỉnh giá, tiến độ và gia hạn hợp đồng."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Dân sự 91/2015/QH13 (Điều 403: Phụ lục hợp đồng; Điều 421: Sửa đổi hợp đồng).
- Luật Thương mại 36/2005/QH11 (nguyên tắc thỏa thuận sửa đổi hợp đồng thương mại).
- Nguyên tắc pháp lý: Phụ lục là bộ phận không thể tách rời của hợp đồng chính và không được trái với nội dung hợp đồng (trừ trường hợp sửa đổi trực tiếp điều khoản cụ thể).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin Hợp đồng gốc** | Số hợp đồng, tên hợp đồng, ngày ký và các Phụ lục trước đó (nếu có). |
| **Thông tin Hai Bên** | Tên pháp nhân, MST, người đại diện (cập nhật nếu có thay đổi địa chỉ/người đại diện so với hợp đồng gốc). |
| **Các Điều khoản cần sửa đổi** | Chỉ rõ Điều/Khoản nào trong hợp đồng gốc bị thay thế, sửa đổi hoặc bổ sung. |
| **Nội dung thay đổi cụ thể** | Giá mới, phạm vi mới, tiến độ mới hoặc thời hạn gia hạn mới. |
| **Thời điểm áp dụng thay đổi** | Ngày bắt đầu áp dụng mức giá mới/tiến độ mới (không ảnh hưởng các đợt đã nghiệm thu trước đó). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin Hợp đồng gốc": "<Số hợp đồng, tên hợp đồng, ngày ký và các Phụ lụ>",
  "Thông tin Hai Bên": "<Tên pháp nhân, MST, người đại diện (cập nhật nếu>",
  "Các Điều khoản cần sửa đổi": "<Chỉ rõ Điều/Khoản nào trong hợp đồng gốc bị thay>",
  "Nội dung thay đổi cụ thể": "<Giá mới, phạm vi mới, tiến độ mới hoặc thời hạn >",
  "Thời điểm áp dụng thay đổi": "<Ngày bắt đầu áp dụng mức giá mới/tiến độ mới (kh>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Rà soát điều khoản Sửa đổi và Gia hạn trong Hợp đồng gốc
  - Kiểm tra xem Hợp đồng gốc có quy định điều kiện sửa đổi (ví dụ: phải lập thành văn bản có chữ ký người đại diện) và số thứ tự Phụ lục hiện tại.
  - Kiểm tra xem hợp đồng gốc còn hiệu lực hay đã hết hạn (nếu đã hết hạn thì nên ký hợp đồng mới hoặc ghi rõ hiệu lực hồi tố nếu phù hợp).

### Bước 2: Xác định cấu trúc 'Sửa đổi trực tiếp' (Redline-style) từng Điều khoản
  - Trích dẫn chính xác số Điều, Khoản của Hợp đồng gốc cần sửa đổi (ví dụ: 'Sửa đổi Khoản 2.1 Điều 2 của Hợp đồng số ... như sau:').
  - Viết lại toàn bộ nội dung mới của Khoản đó để tránh hiểu nhầm khi ghép văn bản.

### Bước 3: Quy định rõ Thời điểm áp dụng và Miễn trừ phạt quá khứ (nếu gia hạn)
  - Nếu điều chỉnh giá: Nêu rõ giá mới áp dụng cho các đơn hàng/kỳ dịch vụ kể từ ngày DD/MM/YYYY, các đơn hàng trước ngày này vẫn giữ giá cũ.
  - Nếu gia hạn tiến độ bị trễ: Thỏa thuận rõ việc gia hạn này có đồng nghĩa với việc Bên Mua miễn phạt vi phạm chậm tiến độ cho giai đoạn trước hay không.

### Bước 4: Cài đặt Điều khoản Bảo lưu hiệu lực Hợp đồng gốc
  - Khẳng định tất cả các điều khoản khác của Hợp đồng gốc và các Phụ lục trước đây không được sửa đổi tại Phụ lục này vẫn giữ nguyên giá trị pháp lý.
  - Quy định thứ tự ưu tiên áp dụng: Nếu có mâu thuẫn giữa Hợp đồng gốc và Phụ lục này thì áp dụng theo Phụ lục mới nhất.

### Bước 5: Kiểm tra Thẩm quyền ký và Liên kết chứng từ kế toán
  - Đảm bảo Phụ lục được ký bởi Người đại diện theo pháp luật hoặc người được ủy quyền hợp lệ của cả hai bên.
  - Đính kèm Phụ lục vào bộ hồ sơ hợp đồng gốc để kế toán đối chiếu khi xuất/nhận hóa đơn theo mức giá mới.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Đánh số Phụ lục: Phụ lục số 01/PLHĐ-[Số HĐ gốc] hoặc Phụ lục 01 sửa đổi, bổ sung Hợp đồng số [X].
- Điều khoản ưu tiên văn bản: 'Trong trường hợp có sự khác biệt giữa nội dung Phụ lục này và Hợp đồng chính, nội dung tại Phụ lục này sẽ được ưu tiên áp dụng đối với các vấn đề được điều chỉnh tại đây.'
- Hợp đồng đã hết hạn: Không nên dùng Phụ lục gia hạn cho hợp đồng đã hết hiệu lực quá lâu; nên ký Hợp đồng mới để đảm bảo chặt chẽ pháp lý.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Viết Phụ lục sửa đổi chung chung mà không chỉ rõ sửa Điều nào, Khoản nào của Hợp đồng gốc, tạo ra hai điều khoản mâu thuẫn nhau cùng tồn tại.
- [!] Gia hạn tiến độ giao hàng nhưng không nói rõ có miễn phạt chậm tiến độ của kỳ trước hay không, dẫn đến tranh chấp khấu trừ tiền khi thanh toán.
- [!] Ký Phụ lục điều chỉnh giá nhưng quên cập nhật thông tin thay đổi người đại diện hoặc địa chỉ xuất hóa đơn mới của doanh nghiệp.

### Checklist đầu ra bắt buộc
- [ ] Phụ lục hợp đồng sửa đổi/bổ sung/gia hạn đúng thể thức pháp lý.
- [ ] Dẫn chiếu chính xác Điều/Khoản được sửa đổi và thời điểm bắt đầu áp dụng.
- [ ] Điều khoản bảo lưu hiệu lực các phần còn lại và thứ tự ưu tiên áp dụng.
- [ ] Xử lý rõ ràng vấn đề miễn/giữ phạt vi phạm (nếu là phụ lục gia hạn tiến độ).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ctr-contract-addendum-amendment.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ctr-contract-addendum-amendment` (Windows) hoặc `~/.gemini/config/plugins/ctr-contract-addendum-amendment` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ctr-contract-addendum-amendment/` vào `.agents/skills/ctr-contract-addendum-amendment` hoặc `.claude/skills/ctr-contract-addendum-amendment`.

### Cấu trúc tệp trong Repository
```text
ctr-contract-addendum-amendment/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ctr-contract-addendum-amendment/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
