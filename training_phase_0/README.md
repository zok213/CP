# Giai Đoạn 0: Khởi Động & Thiết Lập Cỗ Máy Kỷ Luật

**Góc nhìn của một Chuyên gia Kỹ thuật (Expert Engineer):**
Giai đoạn này không học thuật toán. Mục đích duy nhất là: (1) thiết lập môi trường làm việc chuẩn công nghiệp, (2) đo lường baseline chính xác, (3) xây dựng mental model đúng về Python trong Competitive Programming, và (4) rèn luyện quy trình kỷ luật thép. Xây nhà không có móng, mọi lý thuyết ở Giai đoạn 1 sẽ sụp đổ.

---

## PHẦN 1: KỶ LUẬT THÉP (THE ENGINEERING WORKFLOW)

### 1.1 Git & Version Control: Bằng Chứng Của Sự Chăm Chỉ
Trong kỹ nghệ phần mềm, không có code nào tồn tại nếu nó không nằm trên Git. Việc lưu trữ bằng Git không chỉ để "backup", mà là để theo dõi tiến độ thực sự (Real Progress).
- **Mỗi bài toán AC (Accepted) là một chiến thắng:** Hãy lưu nó lại.
- **Workflow chuẩn:** Sau khi Codeforces hiện chữ `Accepted`, chạy script tự động `auto_commit.py` (hoặc tự gõ `git add .`, `git commit -m "AC: Tên bài"`, `git push`).
- Khi bạn nhìn lại sau 3 tháng, biểu đồ commit xanh mướt trên GitHub chính là bằng chứng thép cho nỗ lực của bạn.

### 1.2 Tương tác với Antigravity (AI Mentor): Trợ Lý Phân Tích
Sử dụng AI KHÔNG PHẢI ĐỂ LẤY CODE GIẢI BÀI. Nếu bạn bảo AI sinh code để nộp, bạn sẽ mãi kẹt ở rank 800. Dùng AI như một Senior Engineer (Pair Programming):
- **Phân tích độ phức tạp (Complexity Analysis):** Dán đoạn code vào và hỏi: *"Đoạn while lồng for này là O(N) hay O(N^2)? Liệu có bị TLE với N=10^5 không?"*
- **Socratic Mentor:** Xin gợi ý (Hint) thay vì xin đáp án.

### 1.3 Quy Trình 4 Bước Đạt Đỉnh (The 4-Stage Mastery Protocol)
Tuyệt đối tuân thủ khi giải quyết mọi bài tập từ nay về sau.

- 🔴 **Stage 1: The Struggle (Chủ động đối mặt - 45 đến 60 phút):** Đọc đề, lấy giấy bút ra vẽ. Tự code, tự submit, tự debug bằng `print()`. Sự bế tắc chính là lúc não bộ đang xây dựng liên kết nơ-ron mới.
- 🟡 **Stage 2: Socratic Hinting (Xin gợi ý nhỏ từ AI):** Cung cấp đề bài và code đang viết dở cho AI: *"Em đang định dùng mảng cộng dồn nhưng bị sai. Cho em MỘT HINT NHỎ về cấu trúc dữ liệu, KHÔNG ĐƯỢC GIẢI."*
- 🟠 **Stage 3: Readline Editorial (Đọc giải TỪNG DÒNG MỘT):** Nếu 2-3 hints vẫn tắc, mở Hướng dẫn giải gốc. Đọc chậm từng dòng một. Nếu đọc đến dòng thứ 2 và chợt lóe lên ý tưởng -> **DỪNG ĐỌC NGAY LẬP TỨC!** Đóng Editorial, tự code tiếp ý tưởng đó.
- 🟢 **Stage 4: Full Editorial & Blind Implementation (Mô phỏng mù):** Nếu bài quá khó, đọc toàn bộ Editorial (hiểu thật cặn kẽ). Sau đó **GẤP TÀI LIỆU LẠI**. Nhìn vào màn hình trống, tự gõ lại thuật toán từ Zero bằng trí nhớ. TUYỆT ĐỐI KHÔNG COPY-PASTE.

---

## PHẦN 2: THIẾT LẬP MÔI TRƯỜNG CHIẾN ĐẤU

Mỗi phút setup environment trong lúc contest = 1 phút mất đi để suy nghĩ. Môi trường phải "autopilot".

### 2.1 Runtime & Compiler
- **CPython 3.13+** (Dùng để develop và debug: Báo lỗi cực rõ).
- **PyPy 7.3.15+** (Dùng để submit: Nhanh hơn 3–4x cho vòng lặp `for`/`while`).
- *Luôn ưu tiên submit bằng PyPy trên Codeforces/AtCoder.*

### 2.2 VS Code Setup
Tạo hai tasks trong `.vscode/tasks.json` (Gắn phím tắt `Ctrl+F5` để chạy PyPy + input):
- Task "Run CPython": `python3 ${file}`
- Task "Run PyPy": `pypy3 ${file}`
- Task "Run with input": `pypy3 ${file} < input.txt`

### 2.3 Template Files (Dùng cho mọi bài)
Tạo sẵn ở `templates/`:
- `template_basic.py`: Dùng hàm nhập xuất nhanh `sys.stdin.readline` (Dành cho 80% bài).
- `template_fast.py`: Dùng `sys.stdin.buffer.read().split()` (Dùng khi input cực lớn N > 2×10⁵).

---

## PHẦN 3: MENTAL MODEL ĐÚNG VỀ PYTHON PERFORMANCE

Người không biết sẽ "optimize" Python bằng cách cài thư viện `numpy` (không cho phép trong CP). Người hiểu sâu sẽ đẩy tính toán sang **C-backed functions**.

- Mọi vòng lặp Python (`for i in range(n)`) đều sinh ra hàng tá thao tác ngầm (Python wrapper overhead).
- **Tuyệt chiêu:** Dùng Built-in của Python vì chúng được viết bằng ngôn ngữ C.
  - Chậm: `for x in arr: total += x`
  - Chớp nhoáng: `sum(arr)` (Code chạy hoàn toàn bằng C).
  - Tương tự với: `sorted()`, `list.sort()`, `heapq`, `math.gcd`, `bisect`.
- **Nguyên tắc:** Bất cứ khi nào bài có N > 10^6, phải hạn chế loop Python thuần và đẩy về C-backed.

---

## PHẦN 4: FAST I/O - CHỐNG TLE NGAY TỪ ĐẦU

I/O bottleneck là nguyên nhân TLE (Time Limit Exceeded) thứ hai phổ biến nhất. **Không bao giờ dùng hàm `input()` và `print()` thông thường trong vòng lặp!**

| Hàm Nhập Xuất | Tốc độ đo (N=10⁶) | Khi nào dùng |
|---|---|---|
| `input()` trong loop | ~8.5s | **KHÔNG BAO GIỜ** |
| `sys.stdin.readline()` | ~3.8s | Căn bản, N ≤ 5×10⁴ |
| `sys.stdin.buffer.read().split()` | ~0.55s | Bài mảng khổng lồ N > 2×10⁵ |
| `print()` trong loop | ~1.6s | **KHÔNG BAO GIỜ** |
| `sys.stdout.write()` một lần | ~0.02s | Nối các đáp án thành mảng rồi print 1 lần |

**Mốc kiểm tra:** Viết được template `sys.stdin.readline` không cần nhìn trong vòng 90 giây.

---

## PHẦN 5: ĐO BASELINE CHÍNH XÁC (ZERO POINT)

Bạn không thể biết mình tiến bộ thế nào nếu không có vạch xuất phát. 

**Nhiệm vụ khởi động (Thực hiện trước khi vào Giai Đoạn 1):**
1. **Làm 20 bài CF rating 800–900 trong 2 ngày:** Không nhìn tag, không tra cứu, không dùng AI. 
2. **Virtual Contest:** Làm 1 CF Div.3 virtual (Đặt đồng hồ đếm ngược 2 giờ, không internet ngoài CF).
3. **Ghi lại 6 chỉ số vào `progress_tracker.csv`:**
   - Tỉ lệ AC / Tổng số bài làm
   - Thời gian trung bình giải bài 800
   - Thời gian trung bình giải bài 900
   - Số bài giải được trong 2 tiếng Virtual
   - Điểm yếu nhất (Chủ đề gây khó chịu)
   - Điểm mạnh nhất.

Sau mỗi giai đoạn, hãy đo lại và tận hưởng cảm giác các chỉ số này thay đổi! 
**Welcome to the real engineering path.**
