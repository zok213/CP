# Giai Đoạn 0: Cỗ Máy Kỷ Luật (The Engineering Workflow & Protocol)

**Góc nhìn của một Chuyên gia Kỹ thuật (Expert Engineer):**
Lập trình thi đấu (Competitive Programming - CP) không phải là một bài kiểm tra IQ. Nó là **Sự phản xạ được rèn luyện qua tính kỷ luật**. Đừng lao vào code ngay lập tức. Giai đoạn 0 này thiết lập "Hệ điều hành tư duy" và môi trường làm việc chuyên nghiệp. Nếu bạn phá vỡ các quy tắc ở đây, mọi lý thuyết ở Giai đoạn 1 sẽ trở nên vô nghĩa.

---

## 1. Git & Version Control: Bằng Chứng Của Sự Chăm Chỉ
Trong kỹ nghệ phần mềm, không có code nào tồn tại nếu nó không nằm trên Git. Việc lưu trữ bằng Git không chỉ để "backup", mà là để theo dõi tiến độ thực sự (Real Progress).

- **Mỗi bài toán AC (Accepted) là một chiến thắng:** Hãy lưu nó lại.
- **Workflow chuẩn:** Sau khi màn hình Codeforces hiện chữ `Accepted`, chạy script tự động `auto_commit.py` (hoặc tự gõ `git add .`, `git commit -m "AC: Tên bài - Thuật toán đã dùng"`, `git push`).
- **Mục đích:** Xây dựng một Repository trên GitHub rực sáng màu xanh. Khi bạn nhìn lại sau 3 tháng, 300 commits đó chính là bằng chứng thép cho nỗ lực của bạn.

---

## 2. Tương tác với Antigravity (AI Mentor): Trợ Lý Phân Tích & Tracking
Sử dụng tôi (Antigravity AI) không phải để *LẤY CODE GIẢI BÀI*. Nếu bạn bảo AI sinh code để nộp, bạn sẽ mãi kẹt ở mức rank 800. Hãy dùng tôi như một Senior Engineer ngồi bên cạnh (Pair Programming):

- **Note & Tracking:** Nhờ tôi tóm tắt lại những lỗi sai bạn vừa mắc phải (Ví dụ: "Hôm nay tôi sai bài này vì tràn mảng, hãy ghi chú lại vào Journal").
- **Phân tích độ phức tạp (Complexity Analysis):** Dán đoạn code của bạn vào và hỏi: *"Đoạn while lồng for này của em là O(N) hay O(N^2)? Liệu có bị Time Limit với N=10^5 không?"*
- **Socratic Mentor:** Buộc tôi phải tuân thủ nghiêm ngặt file `mentor_persona_prompt.md`.

---

## 3. Quy Trình 4 Bước Đạt Đỉnh (The 4-Stage Mastery Protocol)
Đây là phần QUAN TRỌNG NHẤT. Tuyệt đối tuân thủ khi giải quyết mọi bài tập từ nay về sau. Đừng bao giờ skip (bỏ qua) bất kỳ bước nào.

### 🔴 Stage 1: The Struggle (Chủ động đối mặt - 45 đến 60 phút)
- **Hành động:** Đọc đề, lấy giấy bút ra vẽ. Tránh xa bàn phím trong 15 phút đầu. 
- **Mindset:** Sự bế tắc (struggle) chính là lúc não bộ đang xây dựng liên kết nơ-ron mới. Đừng vội bỏ cuộc.
- **Thực thi:** Tự code, tự submit, tự debug bằng các lệnh `print()` hoặc bộ test tự chế. Chỉ chuyển sang Stage 2 nếu đã ngồi cày cuốc liên tục quá 60 phút mà vẫn WA (Wrong Answer) hoặc TLE (Time Limit).

### 🟡 Stage 2: Socratic Hinting (Xin gợi ý nhỏ từ AI Mentor)
- **Hành động:** Cung cấp cho tôi đề bài và code bạn đang viết dở, kèm câu hỏi: *"Em đã hiểu đề là tìm X, em đang định dùng mảng cộng dồn nhưng bị sai. Cho em MỘT HINT NHỎ về cấu trúc dữ liệu, KHÔNG ĐƯỢC GIẢI."*
- **Mindset:** Bạn chỉ cần một "cú hích" để tự mình bứt phá. Khi bạn tự giải ra nhờ một hint, não bạn sẽ ghi nhớ nó mãi mãi.

### 🟠 Stage 3: Readline Editorial (Đọc giải TỪNG DÒNG MỘT)
- **Hành động:** Nếu xin 2-3 hints mà vẫn tắc, hãy mở Editorial (Hướng dẫn giải gốc của Codeforces). 
- **Quy tắc Thép:** Đọc chậm từng dòng một. Nếu đọc đến dòng thứ 2 và chợt lóe lên ý tưởng: *"À! Hóa ra là phải Sort mảng lại trước!"* -> **DỪNG ĐỌC NGAY LẬP TỨC!**
- Đóng Editorial lại, quay về IDE và tự code tiếp cái ý tưởng vừa lóe lên đó. 

### 🟢 Stage 4: Full Editorial & Blind Implementation (Mô phỏng mù)
- **Hành động:** Chỉ dùng khi bài toán vượt quá xa tầm hiểu biết. Bạn buộc phải đọc toàn bộ Editorial (hoặc nhờ tôi giải thích cặn kẽ Editorial bằng tiếng Việt).
- **Quy tắc Thép:** Khi đã hiểu toàn bộ thuật toán... **GẤP TÀI LIỆU LẠI (Hoặc tắt tab Editorial đi).** 
- Nhìn vào một màn hình đen trắng trống trơn, tự tay gõ lại toàn bộ thuật toán từ Zero bằng trí nhớ và sự thấu hiểu của chính mình (Blind Implementation).
- TUYỆT ĐỐI KHÔNG COPY-PASTE. Nếu quên một chi tiết, mở lên xem lại, rồi lại ĐÓNG VÀO và gõ tiếp.

---

> **Lời khuyên từ Expert:** 
> Việc làm đúng theo 4 Stage này có thể khiến bạn mất 2-3 tiếng cho một bài khó. Đừng lo lắng! Làm 1 bài theo cách này giúp bạn giỏi lên gấp 10 lần so với việc copy-paste giải của 10 bài khác nhau. Kỷ luật chính là chìa khóa!
