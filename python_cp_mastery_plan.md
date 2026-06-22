# Lộ Trình Thành Thạo Python Lập Trình Thi Đấu

> **Triết lý cốt lõi:** Đây không phải danh sách "học cái gì". Đây là bản thiết kế kỹ thuật — mô tả chính xác *cần làm gì*, *làm như thế nào*, *kiểm tra ra sao*, và *tại sao mỗi bước tồn tại*. Không có câu lệnh mơ hồ như "luyện tập nhiều hơn".
>
> **Áp dụng:** Codeforces · AtCoder · VNOI · LQDOJ · SPOJ · ICPC · HSG Tin học Quốc gia
>
> **Môi trường:** Python 3.13+ (CPython) / PyPy 7.3.15+ · Cập nhật: June 2026
>
> **Mục tiêu đầu ra:** Codeforces Expert (1900+) · AtCoder Yellow · VNOI Top 300 · Đủ năng lực thi ICPC Regional

---

## MỤC LỤC

1. [Bức Tranh Toàn Cảnh & Nguyên Lý Nền Tảng](#1-bức-tranh-toàn-cảnh--nguyên-lý-nền-tảng)
2. [Cách Đọc & Sử Dụng Lộ Trình Này](#2-cách-đọc--sử-dụng-lộ-trình-này)
3. [Giai Đoạn 0 — Khởi Động & Định Vị](#3-giai-đoạn-0--khởi-động--định-vị)
4. [Giai Đoạn 1 — Nền Móng](#4-giai-đoạn-1--nền-móng)
5. [Giai Đoạn 2 — Xây Dựng Kỹ Năng](#5-giai-đoạn-2--xây-dựng-kỹ-năng)
6. [Giai Đoạn 3 — Nâng Cao](#6-giai-đoạn-3--nâng-cao)
7. [Giai Đoạn 4 — Huyền Thoại](#7-giai-đoạn-4--huyền-thoại)
8. [Hệ Thống Kiểm Tra & Đo Lường](#8-hệ-thống-kiểm-tra--đo-lường)
9. [Framework Giải Bài Chi Tiết](#9-framework-giải-bài-chi-tiết)
10. [Hệ Thống Meta-Learning & Spaced Repetition](#10-hệ-thống-meta-learning--spaced-repetition)
11. [Tài Nguyên Chọn Lọc Theo Giai Đoạn](#11-tài-nguyên-chọn-lọc-theo-giai-đoạn)
12. [Cấu Trúc Luyện Tập Hàng Ngày](#12-cấu-trúc-luyện-tập-hàng-ngày)
13. [Những Lỗi Tư Duy & Anti-Patterns](#13-những-lỗi-tư-duy--anti-patterns)
14. [Phụ Lục Kỹ Thuật](#14-phụ-lục-kỹ-thuật)

---

## 1. Bức Tranh Toàn Cảnh & Nguyên Lý Nền Tảng

### 1.1 Mục Tiêu Theo Từng Giai Đoạn

| Giai đoạn | Tên | Mục tiêu CF | Mục tiêu AtCoder | VNOI/LQDOJ | Năng lực thực tế kiểm chứng được |
|---|---|---|---|---|---|
| 0 | Khởi Động | — | — | — | Setup xong, baseline đo được, mental model đúng |
| 1 | Nền Móng | Pupil 900–1000 | Brown 400 | Top 2000 | Giải Div.3 A–C trong 45 phút không tra cứu |
| 2 | Xây Dựng | Specialist 1400 | Teal 1200 | Top 1000 | Giải Div.2 A–D reliably, đôi khi E |
| 3 | Nâng Cao | Expert 1900 | Yellow 2000 | Top 300 | Giải Div.1 A–C, Div.2 toàn bộ |
| 4 | Huyền Thoại | CM 2100+ | Orange 2400+ | Top 50 | Giải Div.1 D–E, AGC A–C |

### 1.2 Nguyên Lý Cốt Lõi — Phân Tích Sâu

**Nguyên lý 1 — Depth over Breadth (Chiều sâu hơn chiều rộng):**

Một người biết Dijkstra đến mức "nhắm mắt implement trong 5 phút, handle mọi edge case, biết khi nào nó fail" sẽ consistently outperform người biết 30 thuật toán ở mức "nhớ tên, biết tên module Python". Lý do: trong contest, bạn không có thời gian "nhớ lại" cách implement. Mọi thứ phải là reflex.

Hệ quả thực tế: với mỗi chủ đề mới, phải học đến khi *thấy nhàm chán* với nó trước khi chuyển sang chủ đề tiếp theo. Chuẩn "nhàm chán" = làm 5 bài liên tiếp mà pattern nhận ra ngay trong 2 phút đầu.

**Nguyên lý 2 — Active Recall > Passive Consumption:**

Đọc editorial mà không tự implement = 0 retention sau 1 tuần. Xem code solution của người khác mà không hiểu từng dòng tại sao = waste of time. Neural pathway cần được *activated* bởi struggle, không phải bởi consumption thụ động.

Protocol bắt buộc: Sau khi đọc editorial — đóng tất cả tài liệu, chờ 30 phút, implement lại từ đầu. Nếu stuck → đọc lại đúng phần bị stuck, implement lại. Lặp lại đến khi implement clean không cần xem.

**Nguyên lý 3 — Measurement Drives Improvement:**

"Tôi đang luyện tập chăm chỉ" không có nghĩa gì nếu không có số liệu. Cần track: tỉ lệ AC lần đầu (target >60%), thời gian trung bình per bài (target giảm mỗi tháng), số bài per giai đoạn, và quan trọng nhất — rating trend trên CF/AtCoder.

Công cụ đo: CF profile graph (rating history), Clist.by để aggregate cross-platform stats, spreadsheet cá nhân để track chi tiết.

**Nguyên lý 4 — Python-Specific Awareness (Không Thể Bỏ Qua):**

Python trong CP là ngôn ngữ *glue*, không phải ngôn ngữ computation. Mọi computation nặng phải được delegate sang C-layer (thư viện chuẩn). Khi bạn viết `for i in range(n): arr[i] += 1`, Python interpreter phải: fetch opcode, decode, lookup variable, call `__add__`, allocate new int object, store — khoảng 10–15 low-level operations per Python "operation". Khi bạn viết `sum(arr)`, tất cả xảy ra trong một C loop với zero Python overhead.

Tư duy phải hình thành: *"Vòng lặp này có thể được thay bằng C-backed call không?"* — đây là câu hỏi chạy ngầm sau mỗi đoạn code.

**Nguyên lý 5 — Contest Simulation Is Non-Negotiable:**

Làm bài lẻ và làm contest là hai kỹ năng khác nhau. Contest thêm: time pressure, context switching giữa các bài, tâm lý học (frustration khi bài không chạy, temptation skip bài dễ để làm bài hấp dẫn hơn), và absence of "I'll look it up" option. Phải train trong điều kiện giống contest thật ít nhất một lần mỗi giai đoạn.

**Nguyên lý 6 — Know When Python Loses:**

Không phải mọi bài đều giải được bằng Python trong time limit. Một senior Python CPer biết khi nào submit Python/PyPy và khi nào "bài này Python không qua được". Tiêu chí ra quyết định phải được internalize thành reflex, không phải "thử rồi xem".

Với PyPy 7.3.15 trên CF/AtCoder năm 2026, rule of thumb:

- O(N) với N ≤ 5×10⁷: OK với PyPy, cẩn thận với CPython
- O(N log N) với N ≤ 2×10⁶: OK với PyPy
- O(N√N) với N ≤ 10⁵: OK với PyPy, cẩn thận nếu constant lớn
- O(N²) với N ≤ 5×10³: OK, nhưng verify constant
- Bất cứ thứ gì có "N > 10⁶ và cần Python pure loop": cân nhắc C++

---

## 2. Cách Đọc & Sử Dụng Lộ Trình Này

### 2.1 Cấu Trúc Của Mỗi Chủ Đề

Mỗi chủ đề trong lộ trình được trình bày theo 7 chiều, theo thứ tự phải đọc:

1. **Tại sao chủ đề này tồn tại:** Bài toán thực tế nào đòi hỏi kỹ thuật này? Nếu không học, bạn bị block ở đâu?
2. **Mental model cần xây dựng:** Không phải "cách sử dụng" — mà là "cách nghĩ". Invariant là gì? Tại sao thuật toán đúng?
3. **Python-specific considerations:** Cái gì khác khi implement bằng Python? Cạm bẫy nào Python-specific?
4. **Lộ trình học chi tiết:** Làm gì, theo thứ tự nào, với bao nhiêu bài?
5. **Mốc kiểm tra "done":** Tiêu chí cụ thể, measurable, không mơ hồ.
6. **Cạm bẫy và anti-patterns:** Những sai lầm phổ biến nhất với chủ đề này.
7. **Kết nối với chủ đề sau:** Tại sao thứ tự này có lý?

### 2.2 Định Nghĩa "Done" — Tiêu Chí Ba Lớp

Một chủ đề chỉ được đánh dấu "done" khi pass đủ cả ba lớp:

**Lớp 1 — Recall Test (Reproduce from blank):**
Đóng tất cả tài liệu. Set timer theo thời gian giới hạn của chủ đề. Implement thuật toán từ đầu, không có reference. Chạy trên ít nhất 3 test cases bao gồm 1 edge case. Pass = implement đúng trong thời gian giới hạn.

**Lớp 2 — Application Test (Transfer to new problems):**
Chọn 3 bài CF/AtCoder chưa gặp bao giờ, không nhìn tag, chỉ nhìn statement. Trong 24 giờ, giải được ít nhất 2/3. Pass = chứng minh bạn có thể nhận ra khi nào dùng chủ đề này trong context mới.

**Lớp 3 — Explanation Test (Teach it back):**
Viết một đoạn text (không có code) giải thích: tại sao thuật toán đúng (correctness), tại sao nó hiệu quả (complexity), và khi nào không nên dùng nó (limitations). Nếu không viết được, chưa hiểu sâu đủ.

### 2.3 Vùng Học Tối Ưu — Calibration

**Cách xác định bài đang ở vùng tối ưu:**

- AC rate 50–70% trong session = vùng tối ưu → tiếp tục
- AC rate >80% = quá dễ → tăng rating filter lên 100–150 points
- AC rate <30% = quá khó → giảm rating filter, review prerequisites
- Thời gian per bài >60 phút consistently = chủ đề chưa internalize → về học lại concept

**Trên Codeforces:** Rating hiện tại R → bài tối ưu ở [R-50, R+250]. Không làm bài dưới R-200 trừ khi spaced repetition review.

**Trên AtCoder ABC:** Nếu đang ở ABC Brown (rating 400), bài tối ưu là ABC C, D từ ABC200–280.

**Trên VNOI/LQDOJ:** Filter theo level tag — học từ "easy" lên "medium" lên "hard" trong mỗi topic category.

---

## 3. Giai Đoạn 0 — Khởi Động & Định Vị

**Mục đích:** Giai đoạn này không học thuật toán. Mục đích duy nhất là: (1) thiết lập môi trường làm việc đúng, (2) đo baseline chính xác, (3) xây dựng mental model đúng về Python trong CP. Không qua giai đoạn này = build trên nền móng sai.

---

### Chủ Đề 0.1 — Thiết Lập Môi Trường Chiến Đấu

**Tại sao quan trọng:**
Mỗi phút setup environment trong lúc contest = 1 phút không giải bài. Môi trường phải được chuẩn hóa đến mức "autopilot" — mở laptop, paste template, start coding. Không nghĩ về tooling khi đang think về algorithm.

**Những gì cần setup, theo thứ tự:**

*Cài đặt runtime:*
Cài CPython 3.13 (python.org) và PyPy3 (pypy.org). Verify bằng `python3 --version` và `pypy3 --version`. Đảm bảo cả hai accessible từ terminal. Tại sao cần cả hai? CPython để develop và debug (better error messages, better IDE support), PyPy để submit (nhanh hơn 3–4x cho loops).

*Editor setup:*
VS Code với extensions: Python (Microsoft), Pylance. Settings quan trọng: `"editor.formatOnSave": false` (đừng để auto-format mess up code khi đang rush), tab size = 4, font monospace. Tạo keybinding để run file hiện tại với `python3` và `pypy3`.

Tạo hai tasks trong `.vscode/tasks.json`:

- Task "Run CPython": `python3 ${file}`
- Task "Run PyPy": `pypy3 ${file}`
- Task "Run with input": `pypy3 ${file} < input.txt`

Bind `Ctrl+F5` = Run với PyPy + input.txt. Trong contest, muscle memory này tiết kiệm 5–10 giây mỗi lần test — nhân với 50 lần test per bài = tiết kiệm đáng kể.

*Cấu trúc thư mục chuẩn hóa:*

```
~/cp/
  cf/
    [year]/
      [round-id]/
        a.py
        b.py
        input.txt
  atcoder/
    [contest]/
      a.py
  vnoi/
    [contest]/
      [problem].py
  templates/
    template_basic.py
    template_fast.py
    template_heavy.py
  notes/
    [topic].md
  journal/
    [YYYY-MM-DD].md
```

*Template files — tạo ngay, không chỉnh sửa sau:*

`template_basic.py`: import sys, `input = sys.stdin.readline`, `sys.stdout.write`. Dùng cho 80% bài.

`template_fast.py`: `sys.stdin.buffer.read().split()`, iterator pattern. Dùng khi N > 2×10⁵.

`template_heavy.py`: threading wrapper, higher recursion limit (cho bài cần DFS sâu với lý do chính đáng). Dùng rất hiếm.

*Setup local judge (tùy chọn nhưng mạnh):*
Cài `competitive-companion` browser extension + `cpboost` hoặc `cf-tool` để: auto-create file structure, auto-fetch test cases từ problem page, run và verify output. Thời gian setup: 30 phút. Thời gian tiết kiệm: vô hạn.

**Mốc kiểm tra:**
Từ "mở terminal trống" đến "đang chạy template trên bài CF cụ thể với input.txt" mất dưới 60 giây. Không phải 2 phút, không phải 90 giây — 60 giây.

---

### Chủ Đề 0.2 — Đo Baseline Chính Xác

**Tại sao quan trọng:**
Không có baseline = không biết mình tiến bộ bao nhiêu = không biết kế hoạch có đang work hay không = không thể adjust. Baseline là điểm zero của ruler.

**Cách đo baseline:**

*Bước 1: Làm 20 bài CF 800–900 trong 2 ngày.* Không nhìn tag, không tra cứu, không dùng AI. Ghi lại: thời gian mỗi bài (từ lúc đọc đến lúc AC), số lần WA, có phải nhìn gợi ý không.

*Bước 2: Tham gia 1 virtual CF Div.3 contest.* Simulate hoàn toàn: đặt timer 2 giờ, không gián đoạn, không internet trừ CF. Ghi lại: giải được bao nhiêu bài, thứ tự giải, thời gian mỗi bài.

*Bước 3: Ghi xuống 6 con số:*

- Số bài AC / tổng số bài thử (tỉ lệ)
- Thời gian trung bình bài 800 (phút)
- Thời gian trung bình bài 900 (phút)
- Số bài giải được trong Div.3 virtual
- Chủ đề nào gây khó khăn nhiều nhất (tự đánh giá)
- Chủ đề nào thấy thoải mái nhất

Đây là baseline. Lưu xuống. Sau mỗi giai đoạn, đo lại và so sánh.

---

### Chủ Đề 0.3 — Mental Model Đúng Về Python Performance

**Tại sao cần học trước khi code bài đầu tiên:**
Mental model sai dẫn đến quyết định sai ngay từ đầu. Ví dụ: người nghĩ "Python chậm vì ngôn ngữ" sẽ "optimize" bằng cách dùng `numpy` hoặc `Cython` — sai hoàn toàn, không được phép trong contest. Người hiểu đúng sẽ "optimize" bằng cách delegate sang thư viện chuẩn C-backed.

**Model đúng — giải thích cơ chế:**

CPython 3.13 execute bytecode qua interpreter loop. Mỗi Python "operation" thực ra là nhiều C operations: load instruction, decode, dispatch, execute. Với PyPy, JIT compiler nhận diện hot loops và compile sang machine code — đó là tại sao PyPy nhanh hơn CPython 3–10 lần cho loop-heavy code.

Nhưng: cả CPython lẫn PyPy đều *không thể* cải thiện performance của code đã chạy trong C. `sorted()`, `sum()`, `list.sort()`, `heapq.heappush()`, `bisect.bisect_left()` — tất cả đều là C functions. PyPy không làm chúng nhanh hơn vì chúng đã ở hardware speed.

Hệ quả chiến lược:

- CPython vs PyPy: quan trọng cho Python loop-heavy code, không quan trọng cho code dùng C-backed functions
- Luôn ưu tiên C-backed over Python loops
- Khi không thể tránh Python loops (DP, graph traversal, custom logic): dùng PyPy
- Khi code chủ yếu là C-backed (sort, BIT, bisect operations): CPython + PyPy difference nhỏ

**Bảng performance thực tế (PyPy 7.3.15, TL = 2 giây, đo June 2026):**

| Operation | CPython ops/s | PyPy ops/s | C baseline |
|---|---|---|---|
| Python `for` loop, empty | ~7×10⁶ | ~3×10⁷ | — |
| `list.append()` in loop | ~5×10⁶ | ~2×10⁷ | — |
| `dict` lookup in loop | ~4×10⁶ | ~1.5×10⁷ | — |
| `sum(list)` | ~4×10⁸ | ~4×10⁸ | C-backed, same |
| `sorted(list)` N=10⁵ | O(N log N) C | O(N log N) C | C-backed, same |
| `heapq.heappush()` | ~3×10⁶ | ~3×10⁶ | C-backed, same |
| `bisect.bisect_left()` | ~5×10⁶ | ~5×10⁶ | C-backed, same |

Observation key: khi code là Python loop, PyPy ~4x faster. Khi code là C-backed, không khác biệt. → Luôn submit PyPy khi available. Khi bài bị TLE ngay cả với PyPy → vấn đề là thuật toán hoặc Python loop quá nhiều, không phải runtime choice.

**Python 3.13 features relevant to CP (June 2026):**

- `math.lcm()` hỗ trợ variadic: `math.lcm(a, b, c)` — tiện cho GCD/LCM nhiều số
- `tomllib` — không relevant
- Free-threaded mode (PEP 703) — không relevant cho single-threaded CP
- Incremental GC improvements — giảm latency spikes trong bài có nhiều object allocation

**PyPy 7.3.15 trên Python 3.10:**
PyPy trên CF/AtCoder tháng 6/2026 thường là PyPy 7.3.15 với Python 3.10 syntax. Một số Python 3.11+ features (như `tomllib`, `ExceptionGroup`) không available. Match syntax với Python 3.10 khi submit PyPy.

---

### Chủ Đề 0.4 — Fast I/O: Học Ngay Từ Ngày Đầu Tiên

**Tại sao đây là chủ đề số 0, không phải số 5:**
I/O bottleneck là nguyên nhân TLE thứ hai phổ biến nhất (sau thuật toán sai complexity). Nếu học I/O muộn, bạn sẽ phải "unlearn" thói quen dùng `input()` — khó hơn là học đúng từ đầu. Từ bài đầu tiên, mọi code phải dùng fast I/O template.

**Tại sao `input()` chậm — cơ chế chi tiết:**
`input()` trong Python thực hiện: (1) system call `read()` vào C buffer, (2) scan buffer tìm newline, (3) copy bytes sang Python string object, (4) strip trailing newline, (5) return Python string. Với N = 10⁵ lần gọi: 10⁵ system calls + 10⁵ Python string allocations = bottleneck nghiêm trọng.

`sys.stdin.readline()`: bypass Python's input() overhead, gọi trực tiếp C readline. Vẫn tạo Python string object per call, nhưng loại bỏ Python wrapper overhead. ~2× faster hơn `input()`.

`sys.stdin.buffer.readline()`: đọc bytes thay vì string, bỏ qua UTF-8 decode step. ~30–40% faster hơn readline() cho ASCII-only input (CP luôn ASCII).

`sys.stdin.buffer.read()`: một system call cho toàn bộ input → toàn bộ data trong memory → split trong C → fastest cho bulk input. Overhead: tất cả data trong memory cùng lúc (OK cho input ≤ 50MB, thường gặp trong CP).

`os.read(0, os.fstat(0).st_size)`: bypass Python buffering hoàn toàn, đọc file descriptor trực tiếp. Marginally faster than buffer.read() cho input rất lớn.

**Bảng so sánh thực đo (10⁶ số nguyên, CPython 3.13):**

| Method | Time | Khi nào dùng |
|---|---|---|
| `input()` trong loop | ~8.5s | **Không bao giờ** |
| `sys.stdin.readline` aliased | ~3.8s | N ≤ 5×10⁴ |
| `sys.stdin.buffer.readline` | ~2.4s | N ≤ 2×10⁵ |
| `sys.stdin.buffer.read().split()` | ~0.55s | N > 2×10⁵ |
| `os.read()` + manual parse | ~0.30s | N > 5×10⁶, edge case |
| `print()` trong loop, N=10⁵ | ~1.6s | **Không bao giờ** |
| `sys.stdout.write()` một lần | ~0.02s | Luôn dùng |

**Output bottleneck — ít được nhớ hơn nhưng quan trọng:**
`print()` gọi Python's I/O layer, format string, thêm newline, flush line buffer. Với 10⁵ calls: 10⁵ string format + 10⁵ buffer flushes. Giải pháp: gom tất cả output vào list, join một lần thành string, write một lần. Không có exception nào cho pattern này.

**Hành động cụ thể:**
Tạo file `template_basic.py` với fast I/O ngay hôm nay. Dùng template này cho mọi bài từ bài đầu tiên. Không được phép dùng `input()` hoặc `print()` trong bất kỳ solution nào từ đây trở đi — không phải vì "best practice" mà vì đây là điều kiện cần để không TLE.

**Mốc kiểm tra:**
Viết template fast I/O từ đầu không nhìn gì trong dưới 90 giây. Giải 5 bài CF 800 với template này trong 1 giờ — tất cả phải pass.

---

## 4. Giai Đoạn 1 — Nền Móng

**Mục đích:** Xây dựng phản xạ cơ bản. Ở cuối Giai đoạn 1, bạn phải có thể ngồi vào bất kỳ bài CF 800–1100 nào và code solution trong 15 phút không tra cứu. Không phải "có thể giải", mà là "có thể giải *nhanh và chính xác* mà không cần dừng để nhớ syntax hay approach".

**Mục tiêu rating:** CF Pupil (900–1000), AtCoder Brown (400), VNOI bắt đầu accumulate points.

---

### Chủ Đề 1.1 — Kiểu Dữ Liệu Cơ Bản & Complexity Thực Tế

**Tại sao phải học complexity trước khi học thuật toán:**
Không biết complexity thực tế của từng operation → không thể estimate xem solution có pass TL không → submit và chờ đợi → mất thời gian trong contest. Phải có thể estimate "solution này ~O(?) với constant ~? → với N = 10⁵ và TL = 2s, có pass không?" trong đầu, không cần tính.

**`list` — Dynamic Array:**

Bên dưới là C array với over-allocation. Khi `append()` vượt capacity, Python allocate array mới với size gấp ~1.125 lần (Python 3.11+ thay đổi growth factor từ ~1.5× để giảm waste), copy tất cả elements sang. Amortized O(1) per append.

Complexity thực tế mọi operation của list:

- `a[i]` = O(1), constant ~1 ns
- `len(a)` = O(1), stored as field
- `a.append(x)` = O(1) amortized, có thể O(N) khi resize
- `a.pop()` = O(1) — giảm len, không resize
- `a.pop(0)` = **O(N)** — TUYỆT ĐỐI KHÔNG DÙNG làm queue
- `a.insert(i, x)` = O(N) — shift elements
- `a[i:j]` = O(j-i) — tạo list mới, copy elements
- `x in a` = O(N) — linear scan
- `a.sort()` = O(N log N) — Timsort, stable, in-place
- `sorted(a)` = O(N log N) — Timsort, trả về list mới
- `a + b` = O(len(a) + len(b)) — tạo list mới
- `a.extend(b)` = O(len(b)) — add vào cuối, efficient hơn `a += b` tạo list mới
- `a.reverse()` = O(N) — in-place
- `a.copy()` = O(N) — shallow copy
- `a[:]` = O(N) — equivalent to copy

Pre-allocation khi biết size: `arr = [0] * n` là O(N) nhưng rất nhanh (một C memset), tốt hơn nhiều so với append N lần. Dùng khi biết trước size.

**`dict` — Hash Table:**

CPython 3.7+ dict là insertion-ordered, implemented bằng compact hash table (indices array + entries array) — cải thiện cache locality so với open addressing truyền thống. Load factor ~2/3.

Complexity:

- `d[k]` = O(1) average, O(N) worst case (hash collision — hiếm gặp với Python built-in types)
- `k in d` = O(1) average
- `d[k] = v` = O(1) average
- `del d[k]` = O(1) average
- `d.keys()`, `d.values()`, `d.items()` = O(1) — trả về view, không copy
- `list(d.keys())` = O(N) — materializes view
- Iteration = O(N)

Khi dùng tuple làm key: `d[(i,j)]` và `d[i,j]` equivalent. Python auto-packs thành tuple. Hash của tuple = combine hash của elements.

**`set` — Hash Set:**

Same implementation as dict nhưng không có values. Tất cả operations tương tự dict. Set operations:

- `a | b` (union) = O(len(a) + len(b))
- `a & b` (intersection) = O(min(len(a), len(b)))
- `a - b` (difference) = O(len(a))
- `a ^ b` (symmetric difference) = O(len(a) + len(b))
- Tất cả đều implemented trong C — efficient

**`deque` — Double-ended Queue:**

Implemented bằng doubly-linked list của fixed-size blocks (64 elements/block). Append/pop ở cả hai đầu là O(1) true (không amortized). Random access `deque[i]` là O(N) — không dùng làm mảng.

Khi nào dùng deque thay list:

- BFS queue: luôn dùng deque (vì `popleft()` O(1))
- Sliding window maximum/minimum với monotonic deque
- Bất kỳ khi nào cần thêm/xóa ở cả hai đầu

Khi nào KHÔNG dùng deque:

- Cần random access: dùng list
- Chỉ thêm/xóa ở một đầu: list đủ và nhanh hơn (better cache locality)

**`defaultdict` và `Counter`:**

`defaultdict(int)`: khi access key chưa có, tự tạo với giá trị `int()` = 0. Không cần check `if k not in d`. Nhanh hơn `dict.get(k, 0)` trong loop vì tránh Python function call overhead.

`Counter`: subclass của dict, `_count_elements()` là C function — nhanh hơn manual loop `for x in arr: cnt[x] += 1`. `most_common(k)` dùng `heapq.nlargest` internally. Hỗ trợ arithmetic: `c1 + c2`, `c1 - c2`, `c1 & c2` (intersection, min counts), `c1 | c2` (union, max counts).

**Hành động cụ thể:**

Benchmark tất cả operations trên máy cá nhân. Không phải đọc — phải đo. Tạo file `benchmarks/data_structures.py`, measure:

- List append 10⁶ lần vs pre-allocated list
- `x in list` vs `x in set` với N = 10⁴
- `list.pop(0)` N lần vs `deque.popleft()` N lần
- dict lookup 10⁶ lần vs list lookup

Ghi số liệu xuống. Các con số này sẽ trở thành intuition của bạn.

**Mốc kiểm tra:**
Không nhìn tài liệu, trả lời 10 câu hỏi complexity (ví dụ: "list.insert(0, x) là O(?)", "set intersection của hai set size N là O(?)"). Pass 9/10.

---

### Chủ Đề 1.2 — Sorting: Timsort & `bisect`

**Tại sao sorting là nền tảng:**
Sorting xuất hiện trong ~40% bài CP, hoặc trực tiếp hoặc là preprocessing step. Hiểu Timsort giải thích tại sao built-in sort nhanh hơn bất kỳ sort tự viết bằng Python nào, và cho phép bạn tận dụng properties của Timsort (nearly-sorted data).

**Timsort — Cơ Chế:**
Timsort là hybrid của merge sort và insertion sort, được thiết kế bởi Tim Peters năm 2002 cho Python (sau đó adopted bởi Java, Android). Key insight: data thực tế thường có "natural runs" — đoạn đã sorted. Timsort:

1. Scan array, nhận diện natural runs (ascending hoặc descending). Đảo ngược descending runs.
2. Với runs quá ngắn (<64 elements), mở rộng bằng insertion sort (fast cho small arrays do cache efficiency).
3. Merge runs theo "merge stack" với invariant đảm bảo merge ratio tối ưu.

Complexity: O(N log N) worst case, O(N) best case (fully sorted). Stable (preserve relative order of equal elements — quan trọng cho multi-key sort).

Hệ quả CP: bài có input "nearly sorted" thực ra chạy nhanh hơn O(N log N). Không phải concern thường, nhưng tốt để biết.

**`key` parameter — Schwartzian Transform:**
`sorted(arr, key=f)`: Python không gọi `f` trong mỗi comparison. Thay vào đó: (1) gọi `f(x)` cho mỗi `x` một lần → list of keys, (2) sort keys (C-level), (3) reconstruct array theo key order. Total: N calls to `f` + C-level sort. Efficient hơn custom comparator.

Multi-key sort: `key=lambda x: (-x[0], x[1])` — sort theo x[0] giảm dần, ties theo x[1] tăng dần. Không cần `cmp_to_key` cho hầu hết trường hợp. Dùng `functools.cmp_to_key` chỉ khi comparator thực sự không reducible về key function.

**`bisect` — Binary Search C-backed:**
Module `bisect` implement binary search trong `_bisectmodule.c` (C). Nhanh hơn tự viết binary search bằng Python 2–3 lần.

`bisect_left(a, x)`: tìm index nhỏ nhất `i` sao cho `a[i] >= x`. Equivalent với `lower_bound` trong C++. Precondition: `a` phải sorted.

`bisect_right(a, x)`: tìm index nhỏ nhất `i` sao cho `a[i] > x`. Equivalent với `upper_bound`.

Patterns quan trọng phải thuộc lòng:

- Đếm phần tử `< x`: `bisect_left(a, x)`
- Đếm phần tử `<= x`: `bisect_right(a, x)`
- Đếm phần tử `== x`: `bisect_right(a, x) - bisect_left(a, x)`
- Đếm phần tử trong `[lo, hi]`: `bisect_right(a, hi) - bisect_left(a, lo)`
- Phần tử nhỏ nhất `>= x` (lower_bound): `a[bisect_left(a, x)]` nếu index valid
- Phần tử lớn nhất `<= x` (upper_bound-1): `a[bisect_right(a, x) - 1]` nếu index valid

Cả hai function nhận optional `lo` và `hi` parameters để search trong sub-range — dùng khi bạn biết answer trong khoảng cụ thể.

**`insort_left` / `insort_right`:** Insert phần tử vào sorted list giữ sort order. Tìm vị trí O(log N) bằng binary search + insert O(N) do shift. Chỉ dùng khi N nhỏ (< 1000). Với N lớn: dùng SortedList từ `sortedcontainers` library (nếu available) hoặc BIT/SegTree.

**Hành động cụ thể:**
Làm 15 bài CF 900–1200 có tag "sortings" + 10 bài có tag "binary search" (trên sorted array, không phải binary search on answer — cái đó ở giai đoạn sau). Sau mỗi bài: ghi lại pattern đã dùng từ list patterns ở trên.

**Mốc kiểm tra:**
Nhìn vào 5 bài CF 1000–1200 với sorting/bisect, trong 30 giây per bài nhận ra pattern nào trong danh sách trên được dùng.

---

### Chủ Đề 1.3 — Prefix Sum, Difference Array, Two-Pointer, Sliding Window

**Tại sao nhóm này học cùng nhau:**
Bốn kỹ thuật này đều giải quyết cùng một class problem: "queries/updates trên range của array". Chúng tạo thành spectrum từ static (prefix sum, O(1) query sau O(N) build) đến dynamic (sliding window, O(N) total). Học cùng nhau để biết khi nào dùng cái nào.

**Prefix Sum — Cơ Chế và Variants:**

Ý tưởng: precompute `pre[i] = sum(arr[0..i-1])` để answer "sum(arr[l..r]) = pre[r+1] - pre[l]" trong O(1). Trade-off: O(N) build time + O(N) memory vs O(1) query. Chỉ works với static arrays (không update sau khi build).

`itertools.accumulate()` trong Python: C-backed, nhanh hơn tự viết loop. `list(accumulate(arr))` tạo prefix sum array. Có thể custom operation: `accumulate(arr, min)` cho prefix minimum, `accumulate(arr, operator.xor)` cho prefix XOR.

Variants:

- Prefix XOR: `pre_xor[i] = arr[0] ^ arr[1] ^ ... ^ arr[i-1]`. XOR trên range [l,r] = `pre_xor[r+1] ^ pre_xor[l]`. Dùng trong bài "xor của subarray".
- Prefix count: đếm số lần điều kiện thỏa trong prefix. Ví dụ: `pre_pos[i]` = số phần tử dương trong arr[0..i-1].
- 2D prefix sum: `pre[i][j] = sum(grid[0..i-1][0..j-1])`. Query rectangle [r1,c1,r2,c2] = inclusion-exclusion trong O(1). Build O(NM). Pattern nhận dạng: "sum/count trong rectangle, nhiều queries".

**Difference Array — Inverse của Prefix Sum:**
Khi cần "range update, point query" (thêm val vào arr[l..r] nhiều lần, sau đó query arr[i]), difference array là O(1) per update + O(N) reconstruct. `diff[l] += val; diff[r+1] -= val;` → `prefix_sum(diff) = arr` sau tất cả updates.

Khi nào dùng: bài "offline range updates, sau đó query all positions" hoặc "apply N range additions, then print final array".

2D difference array: range update trên rectangle với O(1) per update, O(NM) reconstruct.

**Two-Pointer — Cơ Chế Đúng:**

Two-pointer không phải "dùng hai biến l và r". Cái quan trọng là invariant: cả `l` và `r` chỉ di chuyển một chiều (không bao giờ lùi). Vì vậy, tổng movement của cả hai là O(N), dù có bao nhiêu iterations trong vòng lặp.

Điều kiện để two-pointer áp dụng: bài có "monotone property" — khi window [l,r] thỏa condition và `r` tăng, condition thay đổi theo một hướng nhất định (xấu đi hoặc tốt lên). Nếu không có monotone property, không thể dùng two-pointer.

Cách xác định "move l hay r": Khi condition không thỏa, xác định "tôi cần window nhỏ hơn hay bắt đầu từ điểm khác?" → move l. Khi cần extend window → move r. Luôn nghĩ về invariant: "sau mỗi iteration, điều gì đúng về l và r?"

**Sliding Window Maximum/Minimum — Monotonic Deque:**

Window size cố định k. Naive: max của mỗi window O(k) → tổng O(Nk). Với monotonic deque: O(N) tổng.

Invariant của monotonic deque: deque luôn giảm dần (cho maximum). Khi thêm element mới `arr[r]`:

1. Pop phần tử cuối deque nếu ≤ `arr[r]` (chúng sẽ không bao giờ là maximum khi `arr[r]` còn trong window)
2. Push `r` vào deque
3. Pop phần tử đầu nếu nằm ngoài window (index < l)
4. Maximum của window = `arr[deque[0]]`

Tại sao lưu indices thay vì values: cần biết khi nào element ra khỏi window (khi index < l).

**Hành động cụ thể:**

Làm 10 bài prefix sum CF 900–1200. Làm 10 bài two-pointer CF 1000–1300. Làm 8 bài sliding window maximum CF 1100–1400. Sau mỗi bài, viết một câu: "Bài này dùng kỹ thuật X vì property Y." Nếu không viết được câu này, chưa hiểu đủ.

**Mốc kiểm tra:**
Nhìn vào bài mới, trong 2 phút xác định: (a) đây là prefix sum, two-pointer, sliding window, hay difference array? (b) Tại sao? Làm 5 bài không nhìn tag, đúng 4/5.

---

### Chủ Đề 1.4 — Greedy: Nhận Diện và Prove

**Tại sao greedy khó hơn tưởng:**
Greedy algorithms thoạt nhìn "obviously correct" nhưng thực ra có thể sai. Nhiều bài CF 1200–1400 là "bài greedy nhưng greedy sai dễ nghĩ đến, greedy đúng khó nhận ra". Kỹ năng quan trọng không phải là "implement greedy" (trivial) mà là "prove greedy đúng" (khó).

**Hai cách prove greedy:**

*Exchange Argument:* Giả sử solution optimal S*không follow greedy choice G. Chỉ ra rằng có thể transform S* thành S' = S*với G được áp dụng, và S' không tệ hơn S* (hoặc tốt hơn). Lặp lại → greedy solution không tệ hơn optimal → greedy optimal.

Ví dụ: "Sắp xếp jobs theo deadline để minimize lateness" — nếu S* không sort theo deadline, có cặp jobs i, j với deadline_i < deadline_j nhưng j scheduled trước i. Swap i, j → total lateness không tăng (provably). Lặp cho tất cả inversions → đạt sorted solution.

*Greedy Stays Ahead:* Chứng minh bằng induction rằng sau k steps, greedy solution "at least as good" as bất kỳ solution nào. Khó hơn exchange argument nhưng đôi khi cần.

**Pattern nhận dạng greedy:**

Keywords trong đề: "minimize total cost", "maximize items taken", "earliest deadline first", "choose at each step" — có thể là greedy. Nhưng phải prove trước khi commit.

Red flags greedy sai: bài có subproblems phụ thuộc nhau phức tạp (→ DP thay vì greedy), bài có constraints làm greedy choice ở step này affect future choices theo cách không predictable.

**Hành động cụ thể:**

Làm 15 bài CF 900–1300 tag "greedy". Với mỗi bài, trước khi code: viết ra exchange argument tại sao greedy đúng. Nếu không viết được → implement brute force trước, stress test greedy so với brute force.

**Mốc kiểm tra:**
Làm 5 bài CF 1100–1300 không nhìn tag. Với bài nào đúng là greedy: implement đúng và viết được proof ngắn. Với bài nào thực ra là DP: nhận ra và chuyển sang DP approach.

---

### Chủ Đề 1.5 — Number Theory Cơ Bản: Sieve, GCD, Modular Arithmetic

**Tại sao cần học sớm:**
Number theory xuất hiện trong ~25% bài CF, thường là prerequisite cho bài DP/combinatorics/math phức tạp hơn. Sieve và GCD là hai tools dùng nhiều nhất.

**GCD/LCM — Tận Dụng Tối Đa Python Built-ins:**

`math.gcd(a, b)` là C implementation của Euclidean algorithm. O(log min(a,b)). Trong Python 3.9+, hỗ trợ variadic: `math.gcd(a, b, c)` = gcd của tất cả. `math.lcm(a, b)` (Python 3.9+), variadic trong Python 3.12+.

GCD của array: `functools.reduce(math.gcd, arr)`. Một dòng, C-backed trong CPython 3.9+ (reduce là Python nhưng gcd là C).

Tính chất cần nhớ: GCD(a, b) = GCD(b, a%b) = GCD(a-b, b). LCM(a,b) = a*b//GCD(a,b) — chia trước để tránh overflow (dù Python không overflow int, thói quen tốt).

**Sieve of Eratosthenes — Tối Ưu Cho Python:**

Standard sieve với `bytearray` thay vì `list[bool]`:

- `bytearray(n+1)`: 1 byte/element, total ~10MB cho N=10⁷
- `list[bool](n+1)`: 28 bytes/element (Python object overhead), total ~280MB cho N=10⁷
- Slice assignment `is_prime[i*i::i] = bytearray(len(...))`: execute trong C, không có Python loop

Tại sao bắt đầu từ `i*i` thay vì `2*i`: mọi composite `j < i²` đã bị đánh dấu bởi prime `p < i` (vì `j = p*k` với `k > 1` và `p < i`). Starting từ `i*i` loại bỏ redundant work.

Sieve complexity: O(N log log N). Constant factor nhỏ vì slice assignment là C-memset-like.

**Segmented Sieve** (cho N > 10⁷): Chia range thành segments size √N. Precompute primes đến √N bằng standard sieve. Cho mỗi segment, đánh dấu composites bằng primes đã biết. Memory: O(√N) thay vì O(N). Cần khi N > 10⁷ và memory limit tight.

**Modular Arithmetic — Rules Không Ngoại Lệ:**

`pow(a, b, mod)` là C implementation của binary exponentiation, O(log b). **Luôn dùng cái này**, không bao giờ tự viết.

Tại sao `(a*b) % mod` có thể wrong: với Python int, không overflow, nên OK. Nhưng nếu a, b ~ 10⁹ thì a*b ~ 10¹⁸ — Python xử lý được nhưng chậm hơn 64-bit int. Không phải vấn đề lớn trong Python, nhưng biết để avoid trong C/C++.

Modular inverse:

- Với mod là prime: `pow(a, mod-2, mod)` (Fermat's little theorem)
- Với mod không phải prime: Extended Euclidean Algorithm
- Precompute factorials + inverse factorials một lần để answer C(n,k) mod p trong O(1)

**Linear Sieve và `min_prime_factor`:**

Linear sieve: O(N) exact, mỗi composite đánh dấu đúng một lần (bởi smallest prime factor). Output: `min_pf[]` array. Lợi ích: factorize bất kỳ số ≤ N trong O(log N) bằng cách lần theo `min_pf`.

Khi nào dùng linear sieve thay vì standard sieve: khi bài cần factorization của nhiều số (không chỉ check prime/composite).

**Hành động cụ thể:**

Implement sieve với bytearray, benchmark so với list[bool] — đo cả time và memory. Làm 15 bài CF 900–1300 tag "number theory" + "math". Implement precomputed factorials + modular inverse một lần, dùng trong mọi bài combinatorics từ đây trở đi.

**Mốc kiểm tra:**
Implement sieve(N) với bytearray trong 5 phút. Implement modular inverse bằng cả Fermat và Extended Euclidean trong 3 phút mỗi cách. Giải 3 bài CF 1100–1300 math/number theory trong 45 phút.

---

### Chủ Đề 1.6 — `collections.heapq`: Priority Queue Cơ Bản

**Tại sao học ở Giai đoạn 1 (không phải 2):**
`heapq` cần cho một số greedy algorithms và sẽ là foundation cho Dijkstra ở Giai đoạn 2. Học sớm để khi cần Dijkstra, không phải học heap từ đầu.

**`heapq` Internals:**

Python's `heapq` là min-heap. Implemented bằng C (`_heapqmodule.c`). Binary heap trên list: `heap[k] <= heap[2k+1]` và `heap[k] <= heap[2k+2]` (0-indexed). Parent của node `i`: `(i-1)//2`. Children của node `i`: `2i+1` và `2i+2`.

Operations và complexity:

- `heappush(heap, x)`: O(log N) — add vào cuối, bubble up
- `heappop(heap)`: O(log N) — remove root (minimum), put last element at root, bubble down
- `heapify(list)`: O(N) — không phải N×heappush! Bottom-up construction
- `heappushpop(heap, x)`: O(log N), tốt hơn push + pop riêng lẻ
- `heapreplace(heap, x)`: O(log N), equivalent `heappop + heappush` nhưng một thao tác
- `nsmallest(k, iterable)`: O(N + k log N) với k nhỏ (heap), O(N log N) với k lớn (sort)
- `nlargest(k, iterable)`: tương tự

**Max-heap pattern:** Negate values: push `-val`, pop và negate lại. Standard Python CP pattern.

**Tuple comparison:** Python so sánh tuples lexicographically từ trái sang phải. `(priority, data)` → sort theo priority trước, ties theo data. Nếu data không comparable (ví dụ list), thêm counter: `(priority, counter, data)`.

**Hành động cụ thể:**
Làm 10 bài CF 1000–1300 tag "greedy" yêu cầu priority queue. Pattern thường gặp: "chọn minimum/maximum liên tục".

**Mốc kiểm tra:**
Implement từ đầu: heappush, heappop, heapify (dùng heapq module nhưng biết internals). Giải 3 bài priority queue CF 1200–1400 trong 1 giờ.

---

### Chủ Đề 1.7 — Giai Đoạn 1: Review & Consolidation

**Mục đích:**

Không học thêm chủ đề mới. Mục đích duy nhất: verify tất cả chủ đề 1.1–1.6 đều pass cả 3 lớp kiểm tra, và identify + fix gaps trước khi tiến vào Giai đoạn 2.

**Cách thực hiện Gap Analysis:**

Lấy tất cả bài đã làm trong Giai đoạn 1. Phân loại:

- AC lần đầu, under 15 phút: mastered ✓
- AC nhưng >30 phút: internalization chưa đủ, làm thêm 5 bài cùng pattern
- WA rồi AC: review mistake, xác định root cause
- Cần nhìn hint: chưa internalize, làm lại từ đầu không nhìn
- Chưa giải được: đưa vào upsolve queue

**Mock Contest:**

Làm 1 CF Div.3 virtual, 1 CF Div.4 virtual. Rules: 2 giờ, không có gì ngoài CF browser, không internet khác. Sau đó: upsolve tất cả bài không giải được trong contest time.

**Mốc tốt nghiệp Giai đoạn 1:**

- CF rating: 900+ (ít nhất tham gia 3–4 contests)
- Recall test pass: tất cả 6 chủ đề
- Mock contest: giải được Div.3 A–C trong 45 phút
- Tỉ lệ AC lần đầu ≥ 55%

---

## 5. Giai Đoạn 2 — Xây Dựng Kỹ Năng

**Mục đích:** Đây là giai đoạn khó nhất về mặt tư duy. Bạn chuyển từ "apply known pattern" sang "recognize which pattern applies và kết hợp patterns". Ở cuối Giai đoạn 2, bạn phải có thể nhìn vào bài CF 1400 và trong 5 phút xác định đúng approach — dù chưa chắc implement ngay được.

**Mục tiêu rating:** CF Specialist (1400), AtCoder Teal (1200), VNOI Top 1000.

---

### Chủ Đề 2.1 — Graph: BFS/DFS Iterative (Bắt Buộc Với Python)

**Tại sao iterative là bắt buộc, không phải tùy chọn:**

Python recursion limit mặc định = 1000 frames. Graph chain N = 10⁵ nodes → DFS depth = 10⁵ → RecursionError.

`sys.setrecursionlimit(10**6)` không đủ an toàn: mỗi Python stack frame ~200 bytes (frame object, local variables, etc). 10⁵ frames = 20MB. Hầu hết OS default stack size = 8MB. Kết quả: Segmentation Fault, không phải RecursionError — crash không catch được.

Threading workaround (`threading.stack_size(64 * 1024 * 1024)`) hoạt động nhưng verbose và dễ bug. Iterative DFS là giải pháp đúng đắn: không có frame overhead, không có recursion limit, cache-friendly hơn.

**Tại sao DFS iterative khó hơn BFS iterative:**

BFS là inherently iterative (queue). DFS iterative cần simulate call stack, bao gồm:

- State khi "entering" node (pre-order)
- State khi "exiting" node sau khi tất cả children xử lý xong (post-order)

Post-order DFS cần thiết cho: topological sort, subtree calculations, SCC detection. Đây là phần khó nhất, phải thực hành nhiều lần.

**Ba variant DFS iterative phải thuộc lòng:**

*Variant 1 — Basic DFS (pre-order only):*
Stack chứa nodes. Pop node, nếu unvisited: mark visited, process, push neighbors. Đảo ngược neighbor list để giữ thứ tự duyệt giống recursion. Dùng cho: connected components, reachability, flood fill.

*Variant 2 — DFS với parent tracking:*
Stack chứa (node, parent). Dùng để detect cycles trong undirected graph (nếu thấy visited node không phải parent → cycle), reconstruct paths, build tree from graph.

*Variant 3 — DFS với pre/post order:*
Stack chứa (node, iterator_of_children). Khi iterator exhausted → node đã xong → append vào post_order. Đây là variant khó nhất và quan trọng nhất. Dùng cho: topological sort, tree DP, SCC.

**BFS — Patterns Phải Nắm:**

Standard BFS: shortest path trong unweighted graph. Mỗi node xử lý đúng một lần. `dist[node]` được set khi push vào queue, không phải khi pop — điều này đảm bảo correctness.

0-1 BFS: edge weights chỉ là 0 hoặc 1. Dùng deque, push vào đầu nếu weight 0, cuối nếu weight 1. O(V+E), không cần heap. Nhận dạng: bài có "free" và "paid" edges.

Multi-source BFS: push tất cả sources vào queue với dist=0 cùng lúc. Equivalent với adding super-source → all sources với weight 0.

Kahn's Algorithm (topological sort bằng BFS): maintain in-degree array. Push nodes với in-degree=0 vào queue. Process: reduce in-degree của neighbors, push nếu in-degree = 0. Dễ implement hơn DFS-based topological sort.

**Connected Components — Patterns:**

Đếm components: DFS/BFS từ mỗi unvisited node, increment counter.

Bipartite check: BFS với 2-coloring. Assign color 0 to source. Neighbors nhận color ngược lại. Nếu neighbor đã có color giống source → not bipartite. Ứng dụng: bài "chia hai nhóm không xung đột".

Cycle detection undirected: DFS, track parent. Nếu gặp visited node không phải parent → back edge → cycle.

Cycle detection directed: DFS với 3 states (WHITE=0, GRAY=1, BLACK=2). GRAY = đang trong call stack. Nếu gặp GRAY node → cycle (back edge).

**Hành động cụ thể:**

Implement tất cả 3 DFS variants từ đầu mà không nhìn, chạy trên test cases tay. Làm 15 bài CF 1100–1400 graph tag. Với mỗi bài: xác định trước khi code — cần DFS hay BFS? Variant nào? Tại sao?

**Mốc kiểm tra:**

- Iterative DFS basic: implement trong 4 phút
- Iterative DFS với post-order: implement trong 7 phút
- BFS chuẩn: implement trong 3 phút
- Kahn's topological sort: implement trong 6 phút
- Giải 3 bài CF 1200–1400 graph trong 90 phút

---

### Chủ Đề 2.2 — Dijkstra & Shortest Path Algorithms

**Mental Model Đúng Về Dijkstra:**

Dijkstra không phải "BFS với weights". Điểm khác biệt fundamental: BFS process nodes theo thứ tự distance (level). Dijkstra process nodes theo thứ tự `dist[u]` — vì weights khác nhau, node gần về edges chưa chắc gần về distance.

Tại sao Dijkstra đúng (invariant): khi node `u` được pop khỏi heap với distance `d`, `d` là final shortest distance. Proof: nếu có path ngắn hơn, path đó phải đi qua node `v` chưa được finalized (chưa pop). Nhưng `dist[v] >= dist[u]` vì `u` pop trước. Và vì edge weights không âm, mọi extension từ `v` không thể tạo path ngắn hơn `dist[u]`. Contradiction.

Tại sao Dijkstra fail với negative weights: invariant "dist[v] >= dist[u] khi u pop trước" không còn đúng nếu có negative edge (v, w) với w < 0 → dist[u+w] < dist[u] dù u pop trước.

**Lazy Deletion Pattern — Tại Sao Không Decrease-Key:**

Heap truyền thống hỗ trợ decrease-key trong O(log N). Python's heapq không hỗ trợ. Thay vào đó: khi tìm được path ngắn hơn đến v, push entry mới `(new_dist, v)` vào heap. Entry cũ với dist lớn hơn vẫn trong heap. Khi pop entry cũ: kiểm tra `if d > dist[u]: continue` — skip (lazy delete).

Overhead: heap có thể chứa O(E) entries (không chỉ O(V)). Tổng complexity: O(E log E) = O(E log V) vì E ≤ V². Trong practice, không ảnh hưởng nhiều vì skip là O(1).

**Bellman-Ford — Khi Nào Cần:**

Dijkstra fail với negative edges → Bellman-Ford. Relaxation: với mỗi edge (u,v,w), nếu `dist[u] + w < dist[v]`: update. Lặp N-1 lần (maximum path length không có cycle là N-1 edges). Complexity: O(VE).

Negative cycle detection: thực hiện iteration thứ N. Nếu vẫn có relaxation → negative cycle tồn tại trong đường đi đến node đó.

SPFA (Shortest Path Faster Algorithm): Bellman-Ford với queue — chỉ relaxation từ nodes vừa được updated. Average case nhanh hơn nhưng worst case vẫn O(VE). Hiệu quả trong practice cho graphs không có negative cycles.

**Floyd-Warshall — All-Pairs Shortest Path:**

O(V³), suitable cho V ≤ 400–500. DP: `dp[k][i][j]` = shortest path từ i đến j chỉ dùng intermediate nodes từ {1..k}. Recurrence: `dp[k][i][j] = min(dp[k-1][i][j], dp[k-1][i][k] + dp[k-1][k][j])`. Space optimization: 2D array, update in-place theo đúng thứ tự.

Negative cycle detection: nếu `dp[i][i] < 0` sau khi chạy xong → negative cycle tồn tại.

**Hành động cụ thể:**

Implement Dijkstra với lazy deletion từ đầu, test trên 3 cases tay bao gồm: disconnected graph, single node, graph với multiple paths. Làm 15 bài CF 1200–1600 shortest path (bao gồm cả negative weight và all-pairs). Sau 10 bài Dijkstra: đặt mục tiêu implement trong 6 phút (giảm từ target 7 phút).

**Mốc kiểm tra:**

- Dijkstra với lazy deletion: implement trong 6 phút
- Bellman-Ford: implement trong 5 phút
- Nhận ra khi nào Dijkstra/Bellman-Ford/Floyd-Warshall trong 1 phút đọc đề

---

### Chủ Đề 2.3 — Dynamic Programming: Foundation & Core Patterns

**Framework Tư Duy DP — Bốn Câu Hỏi Theo Thứ Tự:**

DP không phải "memorize transitions". DP là framework tư duy. Bốn câu hỏi phải được trả lời *theo thứ tự này*, không được skip:

*Câu hỏi 1: State là gì?*

State phải capture đủ thông tin để compute optimal từ state đó đi, không cần biết *how we got here*. Minimal state tốt hơn complex state (ít dimensions = ít computation). Test: "với state (i, j, ...), tôi có đủ thông tin để tính dp[(i,j,...)] không, mà không cần biết lịch sử?"

Red flag: nếu state cần lưu "lịch sử" → có thể state chưa đủ, hoặc bài không phải DP.

*Câu hỏi 2: Transition là gì?*

Từ state S, có thể đến những state nào? Hay ngược lại: state S phụ thuộc vào những state nào trước đó? "Pull" style (dp[i] = f(dp[j] với j < i)) thường dễ implement trong bottom-up. "Push" style (từ dp[i], update dp[j] với j > i) tự nhiên hơn trong memoization.

*Câu hỏi 3: Base case là gì?*

State nào có giá trị rõ ràng không cần tính từ state khác? Thường là: empty prefix, size 0, boundary conditions.

*Câu hỏi 4: Order of computation?*

State S phụ thuộc các state nào phải được tính trước? Bottom-up phải fill đúng thứ tự. Memoization (top-down) handle này tự động — ưu điểm cho bài có complex state space.

**Core Patterns — Phải Master:**

*Knapsack 0/1:* N items, capacity W. `dp[i][w]` = max value dùng items 1..i với capacity ≤ w. Space optimize: 1D array, iterate w từ W về 0 (để tránh reuse item). Tại sao ngược: khi update `dp[w]`, `dp[w-weight_i]` phải là giá trị từ items 1..i-1, không phải 1..i. Iterate xuôi sẽ dùng item i nhiều lần.

*Unbounded Knapsack:* Giống 0/1 nhưng có thể dùng item nhiều lần. Iterate w từ 0 lên (để reuse item).

*LCS (Longest Common Subsequence):* `dp[i][j]` = LCS của s1[0..i-1] và s2[0..j-1]. Transition: nếu s1[i-1] == s2[j-1]: `dp[i][j] = dp[i-1][j-1] + 1`. Else: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`. O(NM) time và space. Space optimize: 2 rows thay vì full 2D array.

*LIS O(N log N):* `tails[i]` = phần tử nhỏ nhất của LIS độ dài i+1. Invariant: `tails` luôn sorted. Với mỗi phần tử x: `bisect_left(tails, x)` = position, replace `tails[pos] = x` (hoặc append nếu pos == len). Length = len(tails). Không phải thuật toán DP thuần — hybrid với binary search. Reconstruct: cần extra bookkeeping.

*Matrix DP:* Grid problems. `dp[i][j]` = answer khi ở cell (i,j). Transitions: từ neighbors hoặc từ boundary. Common: minimum path sum, count paths, largest rectangle in histogram.

*Interval DP:* `dp[i][j]` = answer cho subarray/subinterval [i,j]. Fill theo interval length (length 1 first, then 2, ..., then N). Used in: matrix chain multiplication, optimal BST, palindrome decomposition.

**Top-down vs Bottom-up — Khi Nào Dùng Cái Nào:**

Bottom-up ưu điểm: không có function call overhead, không recursion risk, easier cache optimization. Nhược điểm: phải xác định exact fill order, phải compute tất cả states (kể cả unused).

Top-down (`@lru_cache`) ưu điểm: natural recursive thinking, only compute needed states, easier for complex state spaces. Nhược điểm: function call overhead (mỗi call tạo Python frame), recursion depth limit (mặc dù `lru_cache` không limit depth — call stack vẫn limit), memory overhead của cache dict.

`@lru_cache(maxsize=None)` vs `@cache`: `@cache` là alias của `@lru_cache(maxsize=None)` từ Python 3.9+. Không có eviction → memory grows unbounded. Sau khi dùng xong: `function.cache_clear()` nếu cần release memory.

Rule: Dùng bottom-up khi state space simple và fill order clear. Dùng memoization khi state complex, sparse, hoặc order khó xác định.

**Hành động cụ thể:**

Làm 20 bài DP CF 1100–1500. Phân loại: Knapsack, LIS/LCS, Matrix DP, Interval DP. Với mỗi bài, implement cả bottom-up và top-down để so sánh. Ghi lại: bài nào memoization tự nhiên hơn? Bottom-up nhanh hơn bao nhiêu?

**Mốc kiểm tra:**

- Giải LIS từ đầu (với reconstruction) trong 10 phút
- Giải 0/1 Knapsack + Unbounded Knapsack trong 8 phút mỗi cái
- Nhận ra DP pattern trong 5 bài CF mới (không nhìn tag) đúng 4/5

---

### Chủ Đề 2.4 — DSU (Disjoint Set Union / Union-Find)

**Tại sao DSU là cấu trúc dữ liệu quan trọng nhất chưa học:**

DSU giải quyết class problem mà BFS/DFS không giải quyết được hiệu quả: *dynamic connectivity* — thêm edges vào graph từng bước và query connectivity sau mỗi bước. BFS/DFS yêu cầu graph hoàn chỉnh. DSU handle incremental graph construction.

**Cơ Chế — Path Compression + Union By Rank:**

Represent mỗi component bằng một representative (root). `find(x)`: trả về root của component chứa x. `union(x, y)`: merge component của x và y.

Naive `find`: follow parent pointers đến root. Worst case O(N) per operation (chain).

Path compression: khi `find(x)`, set parent của tất cả nodes trên path đến root = root trực tiếp. Amortizes future finds.

Union by rank (hoặc size): khi merge, attach root của tree nhỏ hơn vào root của tree lớn hơn. Ngăn chain hình thành.

Kết hợp cả hai: amortized O(α(N)) per operation, với α là inverse Ackermann function — practically constant (α(N) ≤ 4 với N ≤ 10¹⁰⁰⁰).

**Variants Quan Trọng:**

*Weighted DSU:* Track "weight" của mỗi node relative to its root. Dùng cho bài "relative comparison" — bài hỏi "x có lớn hơn y không, dựa trên chain of relations". Khi union, update weight consistency.

*Rollback DSU (Offline):* Undo union operations. Dùng union by rank (không path compression để rollback đơn giản). Stack of operations, rollback bằng restore parent và rank. Dùng trong: offline algorithms cần divide-and-conquer on time (dynamic connectivity offline).

*Bipartite check với DSU:* Maintain DSU với "parity" — track liệu path đến root có độ dài chẵn hay lẻ. Dùng trong bài graph bipartite với edge incremental.

**Pattern Nhận Dạng:**

- "Thêm edge từng bước, query connected sau mỗi bước" → DSU
- "Merge groups/sets" → DSU
- "Count components tại mỗi thời điểm" → DSU
- "Union-Find bài toán" — literally nói trong đề → DSU
- "Minimum spanning tree" (Kruskal) → DSU

Khác biệt DSU vs BFS/DFS: BFS/DFS cho *static* graph, DSU cho *dynamic* (incremental edges). Nếu graph đã hoàn chỉnh và bạn chỉ query một lần → BFS/DFS. Nếu edges thêm dần → DSU.

**Hành động cụ thể:**

Implement DSU với path compression + union by rank, test: (1) basic connectivity, (2) count components, (3) detect cycle khi thêm edge. Làm 15 bài CF 1100–1500 tag "dsu". Sau đó: implement weighted DSU cho bài có "relative relations".

**Mốc kiểm tra:**
DSU cơ bản từ đầu trong 5 phút. Weighted DSU trong 10 phút. Giải 3 bài CF 1300–1500 DSU trong 1 giờ.

---

### Chủ Đề 2.5 — Number Theory Nâng Cao & Combinatorics

**Extended Euclidean Algorithm:**

Tìm x, y sao cho `ax + by = gcd(a, b)`. Application: modular inverse khi mod không prime (Extended GCD cho `a*x ≡ 1 (mod m)` khi `gcd(a,m)=1`). Chinese Remainder Theorem reconstruction. Bézout identity in number theory proofs.

Iterative implementation (tránh recursion): dùng loop thay vì recursive calls. Nhanh hơn và không có stack overflow risk.

**Euler's Totient Function:**

`φ(n)` = số integers trong [1, n] coprime với n. Formula: `φ(n) = n × Π(1 - 1/p)` với p là prime factors của n. Sieve of phi: compute φ cho tất cả [1, N] trong O(N log log N).

Application: Euler's theorem: `a^φ(n) ≡ 1 (mod n)` nếu `gcd(a, n) = 1`. Generalization của Fermat's little theorem (Fermat là case n = prime).

**Chinese Remainder Theorem (CRT):**

Hệ congruences: `x ≡ r_i (mod m_i)` với m_i pairwise coprime. Unique solution mod `M = Π m_i`. Application: bài có nhiều modular constraints, combine mod khác nhau.

Garner's algorithm: CRT với không cần m_i coprime — handle overlapping moduli. Dùng trong NTT/FFT context.

**Combinatorics với Precomputed Factorials:**

Pattern chuẩn: precompute `fact[0..N]` và `inv_fact[0..N]` một lần trong O(N). Answer C(n,k) trong O(1): `fact[n] * inv_fact[k] % MOD * inv_fact[n-k] % MOD`. Lucas' theorem cho C(n,k) mod p với p prime nhỏ và n lớn.

Stars and Bars, Inclusion-Exclusion — những formulas khi nào cần trong bài đếm.

**Miller-Rabin Primality Test:**

Deterministic với witnesses cố định cho N ≤ 3.3×10²⁴ (dùng `{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}`). O(k log² N) với k = số witnesses. Dùng khi N lớn (> 10⁶) không thể sieve.

Python implementation đơn giản hơn C++ vì không lo overflow (arbitrary precision int).

**Hành động cụ thể:**

Làm 15 bài CF 1200–1600 math/number theory advanced. Implement CRT, Miller-Rabin, precomputed factorials — mỗi cái implement một lần sạch rồi add vào template.

---

### Chủ Đề 2.6 — Segment Tree & BIT: Range Queries Chuẩn

**Tại sao đây là bước nhảy lớn nhất trong Giai đoạn 2:**

Prefix sum cho static range queries. Khi array có updates → cần BIT hoặc Segment Tree. Đây là line divide giữa Pupil và Specialist: biết khi nào cần dynamic range query và implement được nó.

**BIT — Khi Nào Và Tại Sao:**

BIT (Binary Indexed Tree / Fenwick Tree) implement bằng clever bit manipulation. Idea: `tree[i]` lưu sum của `arr[i - lowbit(i) + 1 .. i]`, với `lowbit(i) = i & (-i)` = lowest set bit của i.

Update `i`: update `tree[i]`, `tree[i + lowbit(i)]`, ... (đi lên).
Query prefix sum `[1..i]`: sum `tree[i]`, `tree[i - lowbit(i)]`, ... (đi xuống).

Tại sao BIT nhanh hơn SegTree trong practice: constant factor nhỏ hơn ~2–3x, cache-friendly (array dày đặc không có pointers), code ngắn hơn (ít bug hơn).

Hạn chế BIT: chỉ tự nhiên với additive operations (sum, XOR, count — tất cả có inverse). Max/min không có inverse → BIT không dùng được cho range max/min query với point update trực tiếp (cần trick đặc biệt hoặc SegTree).

BIT 2D: double loop, update `(x, y)` → update `(x, y)`, `(x, y+lowbit(y))`, `(x+lowbit(x), y)`, ... Complexity O(log N × log M) per operation. Dùng khi N×M ≤ 10⁶ (ví dụ 1000×1000).

**Segment Tree Iterative (Bottom-up):**

Iterative SegTree nhanh hơn recursive ~2x, không có recursion risk, easier to reason about memory. Cấu trúc: array `tree[1..2*size]`. `tree[1]` là root, `tree[size..2*size-1]` là leaves. Parent của `i`: `i >> 1`. Children của `i`: `2*i` và `2*i+1`.

Update leaf `i`: set `tree[size+i]`, propagate lên: `i >>= 1; tree[i] = combine(tree[2*i], tree[2*i+1])` cho đến root.

Query `[l, r)`: di chuyển l và r từ leaf lên. Nếu l là right child (`l & 1`): add `tree[l]` vào result, l++. Nếu r là right child (`r & 1`): r--, add `tree[r]`. Move both up: `l >>= 1; r >>= 1`.

**Lazy Propagation — Range Update:**

Khi range update cần cập nhật O(N) nodes → lazy propagation defer việc propagate xuống children đến khi cần. `lazy[i]` = pending update chưa apply cho subtree của i. Khi cần access children của `i`: apply `lazy[i]` xuống children trước, rồi clear `lazy[i]`.

Điều kiện cần: operation phải composable — hai lazy tags có thể combine thành một. Ví dụ: "add val" + "add val2" = "add val+val2". "Assign val" + "add val2" = "assign val" (assign overrides add). "Assign val" + "assign val2" = "assign val2".

**Phân biệt khi nào dùng BIT vs SegTree:**

Dùng BIT khi: point update + prefix query hoặc range sum query, operation có inverse (sum, XOR, count). Code ngắn hơn, ít bug hơn khi applicable.

Dùng SegTree khi: range update + range query, non-invertible operation (max, min, gcd), cần lazy propagation, cần "persistent" variant, cần merge complex information.

**Hành động cụ thể:**

Implement BIT từ đầu, test: point update + prefix query + range query. Implement iterative SegTree với min và sum (2 versions). Implement LazySegTree với range add + range sum. Làm 20 bài CF 1400–1700 range queries.

**Mốc kiểm tra:**

- BIT từ đầu trong 5 phút
- Iterative SegTree trong 10 phút
- LazySegTree trong 15 phút
- Giải 3 bài CF 1500–1700 range queries trong 2 giờ

---

### Chủ Đề 2.7 — Binary Search on Answer

**Tại sao binary search on answer là technique riêng:**

Binary search trên sorted array (đã học Giai đoạn 1) là technique A. Binary search on answer là technique B — bài không cho sorted array mà bạn binary search trên *không gian kết quả*. Hai kỹ thuật khác hoàn toàn về tư duy nhưng dùng cùng binary search implementation.

**Cơ Chế:**

Bài hỏi "tìm maximum/minimum X thỏa condition C". Nếu: (a) answer có thể binary search trên [lo, hi], và (b) `check(X)` = "X có satisfy C không?" là monotone — nếu X satisfy thì X-1 cũng satisfy (hoặc vice versa) — thì binary search on answer áp dụng.

Pattern `check(X)`: thường là greedy hoặc simple simulation. Khi viết check: "Giả sử answer là X, liệu tôi có thể validate/construct solution trong O(N log N) hay O(N) không?"

Template: `lo = possible minimum, hi = possible maximum`. `while lo < hi: mid = (lo+hi)//2; if check(mid): hi = mid; else: lo = mid+1`. Sau loop: `lo` = minimum X thỏa condition.

**Cạm bẫy:**

Off-by-one trong `(lo+hi)//2` vs `(lo+hi+1)//2`: cần xác định rõ invariant. Cách đơn giản nhất: luôn dùng `lo < hi`, chọn `mid = (lo+hi)//2` cho "minimize", `mid = (lo+hi+1)//2` cho "maximize". Verify với small cases bằng tay.

Integer vs float binary search: với float, cần số lần lặp cố định (thường 100–200 iterations cho precision đủ) thay vì `lo < hi`.

**Hành động cụ thể:**

Làm 15 bài CF 1200–1600 tag "binary search". Với mỗi bài: xác định `check()` function trước khi code anything else. Nếu `check()` không viết được trong 5 phút → approach có thể sai.

**Mốc kiểm tra:**
Nhìn đề mới, trong 2 phút xác định: đây có phải "binary search on answer" không? Tại sao? Làm 5 bài BS on answer, đúng 4/5 approach.

---

### Chủ Đề 2.8 — Giai Đoạn 2: Review & Mock Contests

**Gap Analysis:**

Review tất cả bài Giai đoạn 2. Phân loại weakness:

- Implementation weakness: hiểu approach nhưng code nhiều bug → cần thêm implementation drill
- Pattern recognition weakness: không nhận ra khi nào dùng kỹ thuật → cần thêm bài "không nhìn tag"
- Python optimization weakness: TLE dù algorithm đúng → xem lại I/O, vòng lặp, cấu trúc dữ liệu

**Mock Contests:**

Làm 2 CF Div.2 virtual + 1 AtCoder ABC virtual (ABC250+). After each: upsolve tất cả bài không AC, đọc editorial của bài tiếp theo (bài khó hơn bài giải cuối cùng của mình).

**Mốc tốt nghiệp Giai đoạn 2:**

- CF rating: 1400+ (ít nhất 5 contests)
- Giải CF Div.2 A–C reliably trong 1 giờ
- Recall test pass: tất cả chủ đề 2.1–2.7
- Tỉ lệ AC lần đầu ≥ 60%

---

## 6. Giai Đoạn 3 — Nâng Cao

**Mục đích:** Chuyển từ "Specialist biết techniques" sang "Expert biết kết hợp techniques và giải quyết bài không có obvious approach". Mỗi chủ đề ở Giai đoạn 3 thường là *kết hợp* của nhiều techniques từ Giai đoạn 1–2.

**Mục tiêu rating:** CF Expert (1900), AtCoder Yellow (2000), VNOI Top 300.

---

### Chủ Đề 3.1 — String Algorithms: KMP, Z-function, Rolling Hash

**Tại sao ba algorithms này theo nhóm:**

Ba algorithms giải quyết cùng một family: "pattern trong text", "repeating structures trong string", "compare substrings efficiently". Biết cả ba cho phép chọn cái phù hợp nhất cho từng context, hoặc kết hợp chúng.

**KMP — Failure Function & Correctness:**

Failure function `fail[i]` = length của longest proper prefix của `pattern[0..i]` mà cũng là suffix. "Proper" = không phải toàn bộ string.

Tại sao failure function đúng: khi mismatch tại position j trong pattern, ta biết pattern[0..j-1] đã match. `fail[j-1]` cho biết length của longest prefix của pattern cũng là suffix của matched portion — ta có thể "slide" pattern về để prefix này align với matched suffix, tránh recompute.

Tổng character comparisons: O(N + M). Mỗi character trong text và pattern được processed tối đa 2 lần (match once, unmatch once). Amortized analysis.

Applications ngoài pattern matching:

- Period của string: `n - fail[n-1]` là period nếu `n % (n - fail[n-1]) == 0`
- Number of occurrences của pattern trong text: count khi `j == m` trong search
- Longest prefix of pattern also suffix: `fail[n-1]`

**Z-function — Simpler Mental Model:**

`z[i]` = length của longest common prefix của `s` và `s[i..]`. Z-box `[l, r]` = rightmost interval `[i, i+z[i]-1]`. Mỗi position processed tối đa 2 lần → O(N).

Z-function applications:

- Pattern search: `z_function(pattern + '$' + text)`, tìm `z[i] == len(pattern)` (dấu '$' đảm bảo không match qua boundary)
- Period: nếu `z[i] + i == n`, thì `i` là period
- Palindrome prefix: combine với reversed string

KMP vs Z-function: equivalent power. Z-function thường dễ implement đúng hơn (ít corner cases), KMP có applications trong automata theory (KMP automaton). Trong practice: học Z-function trước nếu muốn implement nhanh.

**Rolling Hash — Anti-Collision Design:**

Hash của substring `s[l..r]` phải:

1. Compute được trong O(1) sau O(N) preprocessing
2. Collision probability gần như 0 (không thể 0)
3. Chống được adversarial inputs (trên CF, tester có thể biết hash function của bạn)

Double hashing với random base: dùng 2 pairs (p1, MOD1) và (p2, MOD2), mỗi pair sinh một hash. Collision chỉ khi cả hai hash đồng thời collide: probability ~1/(MOD1 × MOD2) ≈ 10⁻¹⁸.

Mersenne prime `2^61 - 1` làm MOD: modular reduction cực nhanh vì `x mod (2^k - 1) = (x >> k) + (x & (2^k - 1))` — thay multiplication bằng bit operations.

Random base (random mỗi run): tránh fixed-base anti-hash attacks trên CF. Generator tốt: `random.randint(200, 300)` cho base.

Tại sao không hash single: known attacks có thể generate collision strings nếu biết (p, MOD) cố định. Randomization và double hashing loại bỏ điều này.

**Hành động cụ thể:**

Implement KMP (build fail table + search) từ đầu, test trên 5 cases. Implement Z-function từ đầu. Implement RollingHash class với double hashing và random base. Làm 20 bài CF 1400–1700 string. Mỗi bài: thử giải bằng cả Z và KMP để hiểu equivalence.

**Mốc kiểm tra:**

- KMP từ đầu trong 8 phút
- Z-function từ đầu trong 6 phút
- Rolling Hash với double hash trong 10 phút
- Giải 3 bài string CF 1500–1700 trong 2 giờ

---

### Chủ Đề 3.2 — Advanced Graph: SCC, Bridges, Articulation Points

**Tại sao SCC là bước nhảy quan trọng:**

SCC (Strongly Connected Components) là building block cho nhiều advanced graph algorithms: 2-SAT, condensation DAG (DP trên graph có cycles), Kosaraju-based topological ordering của SCCs. Tarjan's algorithm beautiful nhưng khó implement đúng, đặc biệt iterative version.

**Tarjan SCC — Invariants:**

`disc[v]` = discovery time (DFS order). `low[v]` = minimum disc reachable từ subtree của v qua back/cross edges. Node v là root của SCC khi `low[v] == disc[v]`.

Tại sao `low[v] == disc[v]` → root: nếu `low[v] < disc[v]`, có back edge từ subtree của v đến ancestor của v — ancestor đó trong cùng SCC. Khi v là root, SCC của v = tất cả nodes trong stack kể từ v.

Iterative Tarjan: simulate recursion với explicit stack. State cần track: (node, iterator over children, entering/returning). Phần khó: update `low[parent] = min(low[parent], low[v])` phải xảy ra khi *returning* từ child v, không phải khi entering. Stack cần store trạng thái này.

**Bridges & Articulation Points:**

Bridge: edge (u,v) mà xóa nó tăng số connected components. Nhận biết: trong DFS tree, tree edge (u,v) là bridge nếu `low[v] > disc[u]` (không có back edge từ subtree v lên ancestor của u).

Articulation point: node mà xóa nó tăng số connected components. Hai cases: (1) root của DFS tree với ≥ 2 children, (2) non-root node u với child v sao cho `low[v] >= disc[u]`.

Một gotcha: multigraph (nhiều edges giữa cùng 2 nodes). Phải handle: track edge ID thay vì just parent node, để không đi back qua cùng edge.

**2-SAT — Application Trực Tiếp Của SCC:**

2-SAT: cho N Boolean variables, M clauses dạng `(x_i OR x_j)`. Có assignment thỏa mãn tất cả clauses không?

Construction: mỗi variable `x_i` có hai nodes: `x_i` (true) và `¬x_i` (false). Clause `(a OR b)` → implication `¬a → b` và `¬b → a`. Run SCC trên implication graph. Solution không tồn tại nếu tồn tại variable `x_i` sao cho `x_i` và `¬x_i` trong cùng SCC.

Assignment: với mỗi variable, assign true nếu `¬x_i` topo-before `x_i` trong condensation (index của SCC của `¬x_i` < index của SCC của `x_i` trong reverse topological order).

**Hành động cụ thể:**

Implement iterative Tarjan SCC từ đầu, test trên: (1) simple directed graph, (2) DAG (mỗi node là SCC), (3) strongly connected graph (1 SCC). Implement bridges + articulation points. Implement 2-SAT. Làm 15 bài CF 1500–1900 graph advanced.

**Mốc kiểm tra:**

- Iterative Tarjan SCC trong 12 phút
- Bridges/APs trong 10 phút
- 2-SAT từ scratch trong 15 phút

---

### Chủ Đề 3.3 — Tree Algorithms: LCA, Heavy-Light Decomposition

**LCA với Binary Lifting:**

LCA(u, v) = lowest (deepest) common ancestor. Binary lifting: `up[k][v]` = ancestor thứ 2^k của v. Build bằng BFS (không recursion). O(N log N) build, O(log N) per query.

Query: (1) đồng bộ depth — bring deeper node lên bằng cách apply powers of 2. (2) Binary search cho LCA — với k từ cao xuống thấp: nếu `up[k][u] != up[k][v]`, move cả hai lên.

Khoảng cách giữa u và v: `depth[u] + depth[v] - 2 * depth[LCA(u,v)]`.

**Euler Tour — Biến Tree Thành Array:**

DFS order tour: mỗi node v có `in[v]` (thời điểm vào) và `out[v]` (thời điểm ra). Subtree của v = tất cả nodes với `in[u]` trong `[in[v], out[v]]`. Path query → range query trên DFS order array.

**Heavy-Light Decomposition (HLD):**

HLD chia tree thành "heavy paths". Heavy edge: edge đến child với subtree size lớn nhất. Light edge: tất cả edges còn lại. Key property: từ bất kỳ node đến root, số lần chuyển giữa heavy paths ≤ O(log N) (vì mỗi light edge → subtree size ít nhất đôi).

Với HLD + SegTree: path queries trong O(log² N). Build: assign position trong array cho mỗi node theo HLD order. SegTree trên array này. Query path(u, v): decompose thành O(log N) heavy path segments, query SegTree cho mỗi segment.

**Centroid Decomposition:**

Centroid của tree: node mà khi xóa, mọi component có size ≤ N/2. Mỗi tree có centroid, có thể tìm trong O(N). Centroid decomposition: tìm centroid, xóa nó, recurse trên subtrees. Depth = O(log N).

Application: bài "đếm cặp nodes (u,v) thỏa condition". Với mỗi centroid c, đếm cặp (u,v) mà path qua c. Vì path qua c = path u→c + c→v, có thể combine thông tin từ hai subtrees.

**Hành động cụ thể:**

Implement LCA binary lifting từ đầu (BFS-based). Implement HLD + SegTree. Implement centroid decomposition. Làm 20 bài CF 1600–1900 tree.

**Mốc kiểm tra:**

- LCA từ đầu trong 10 phút
- HLD + SegTree trong 20 phút
- Giải 3 bài tree CF 1600–1800 trong 2.5 giờ

---

### Chủ Đề 3.4 — Advanced DP: Digit DP, Convex Hull Trick, D&C DP

**Digit DP:**

Class bài: "đếm integers trong [L, R] thỏa condition dựa trên digits". Reduction về [0, N]: answer(L, R) = f(R) - f(L-1).

State chuẩn: `(pos, tight, leading_zero, accumulated_property)`. `tight`: liệu chữ số hiện tại bị ràng buộc bởi upper bound. `leading_zero`: chưa có non-zero digit (cần cho một số conditions). `accumulated_property`: thứ gì đó về digits đã chọn (digit sum, digit product, specific patterns).

Iterative vs Memoized: iterative nhanh hơn constant factor (tránh function call overhead). Memoized dễ viết đúng hơn khi state phức tạp. Trong contest: dùng memoized để tránh bug, optimize sang iterative nếu TLE.

Template state transition: với mỗi position `pos`, với mỗi valid state `(tight, prop)`, iterate qua digits d từ 0 đến `limit = digits[pos] if tight else 9`.

**Convex Hull Trick (CHT):**

Optimize DP: `dp[i] = min_{j < i} (m[j] * x[i] + b[j])` — minimize linear function over j.

Geometrically: mỗi j cho một line `y = m[j]*x + b[j]`. Với query `x[i]`, cần tìm minimum. Set of lines forms lower convex hull — dùng deque để maintain.

Điều kiện áp dụng CHT hiệu quả:

- Slopes `m[j]` monotone → dùng deque, O(N) total
- Slopes không monotone → Li Chao Tree, O(N log N)
- Queries `x[i]` monotone với monotone slopes → stack, O(N) total

Pattern nhận dạng: DP transition có dạng "dp[i] = min(dp[j] + f(j)*g(i) + h(j))" với f,g,h là functions → factorize thành linear form.

**Divide & Conquer DP:**

Khi `opt[i] ≤ opt[i+1]` (optimal split point monotone), D&C DP cho O(N log N) thay vì O(N²).

`solve(l, r, opt_l, opt_r)`: tìm `dp[mid]` với optimal trong `[opt_l, opt_r]`. Recurse left và right. Tổng complexity: O(N log N) vì mỗi level của D&C tổng cộng O(N) optimal searches.

Điều kiện monotone: cost function thỏa "totally monotone" hoặc concave/convex (SMAWK theorem generalization).

**Hành động cụ thể:**

Implement digit DP template tổng quát, áp dụng cho 3 bài khác nhau về accumulated property. Implement CHT với monotone slopes + Li Chao Tree cho non-monotone. Làm 20 bài CF 1700–2000 advanced DP.

---

### Chủ Đề 3.5 — Max Flow & Matching

**Dinic's Algorithm:**

Max flow bằng BFS (build level graph) + DFS (find blocking flow). Complexity: O(V²E) general, O(E√V) cho unit capacity.

Tại sao nhanh hơn Ford-Fulkerson/Edmonds-Karp: blocking flow trong mỗi phase augments nhiều paths cùng lúc. Số phases ≤ O(V) (diameter của level graph tăng mỗi phase).

Implementation details:

- Graph representation: cạnh i và cạnh i^1 (XOR để truy cập reverse edge). `cap[i]` và `cap[i^1]` = capacity của forward và reverse edges.
- `level[]`: BFS level. Chỉ traverse edges đến level+1.
- `ptr[]`: pointer đến next unprocessed edge trong DFS (current arc optimization). Critical optimization: bỏ edges đã fully utilized trong DFS.

**Bipartite Matching:**

Hungarian algorithm: O(N³). Dùng Hopcroft-Karp: O(E√V). Hoặc đơn giản nhất trong contest: Dinic's với unit capacity O(E√V).

König's theorem: min vertex cover = max matching trong bipartite graph. Min edge cover = N - max matching.

Flow reduction: nhận ra bài là flow/matching là kỹ năng riêng. Keywords: "assignment", "capacity constraints", "min cut", "disjoint paths", "bipartite partition". Practice với nhiều ví dụ để build intuition.

**Hành động cụ thể:**

Implement Dinic's với current arc optimization từ đầu. Test: max flow, bipartite matching, min cut. Làm 15 bài CF 1700–2000 flow/matching.

**Mốc tốt nghiệp Giai đoạn 3:**

- CF rating: 1900+ (ít nhất 8 contests)
- Giải CF Div.1 A–B reliably, C thỉnh thoảng
- Recall test pass: tất cả chủ đề 3.1–3.5
- Tỉ lệ AC lần đầu ≥ 65%

---

## 7. Giai Đoạn 4 — Huyền Thoại

**Mục đích:** Không còn timeline cố định hay checklist. Giai đoạn này là *continuous exploration* — bạn tiếp tục expand và deepen mãi mãi. Focus là: giải quyết những bài không có obvious pattern, kết hợp techniques theo cách sáng tạo, và build intuition từ hàng trăm bài đã giải.

**Mục tiêu rating:** CF Candidate Master (2100+), AtCoder Orange (2400+), VNOI Top 50.

---

### Chủ Đề 4.1 — Suffix Array & Suffix Automaton

**Suffix Array — Mental Model:**

Suffix Array (SA) = permutation của indices [0..N-1] sao cho `s[SA[0]..] < s[SA[1]..] < ... < s[SA[N-1]..]` (lexicographic order). LCP Array: `lcp[i]` = length of longest common prefix của `s[SA[i-1]..]` và `s[SA[i]..]`.

Tại sao SA powerful: mọi substring query có thể reduce về range query trên SA + LCP array. Tìm pattern P trong text S: binary search trên SA, hai queries cho range [lo, hi] = tất cả suffixes bắt đầu với P. O(|P| log |S|).

Build SA: O(N log²N) với doubling + sorting (dùng Python's Timsort). O(N log N) với radix sort. O(N) với SA-IS — complex nhưng optimal. Trong CP context: O(N log²N) đủ cho N ≤ 10⁵, O(N log N) cho N ≤ 2×10⁵.

Kasai's Algorithm cho LCP: O(N) build sau khi có SA. Key insight: nếu LCP của suffix[i] với predecessor = k, thì LCP của suffix[i+1] với predecessor ≥ k-1. Khai thác điều này để amortize.

**Applications của SA:**

Longest common substring của k strings: concatenate với separators, build SA, binary search + sliding window trên LCP array.

Number of distinct substrings: `N*(N+1)/2 - sum(lcp)`.

Longest repeated substring: max of LCP array.

String matching với wildcards: combine SA với hashing.

**Suffix Automaton:**

SAM là DFA nhỏ nhất nhận mọi substring của S như một accepted string. O(N) nodes và transitions (so với O(N²) substrings). Build incremental: thêm từng character một.

SAM applications: đếm distinct substrings (sum of `len[v] - len[link[v]]`), tìm số lần xuất hiện của substring, Longest Common Substring efficient.

Suffix Automaton vs Suffix Array: SA dễ implement hơn, SAM powerful hơn cho một số applications (đặc biệt online/streaming problems).

**Hành động cụ thể:**

Implement SA O(N log²N) + Kasai's LCP từ đầu. Implement SAM từ đầu. Làm 15 bài CF 1900–2200 string advanced. Target: sau 10 bài SA, implement trong 15 phút.

---

### Chủ Đề 4.2 — Centroid Decomposition & Heavy-Light (Nâng Cao)

**Centroid Decomposition — Deep Dive:**

Tìm centroid: O(N) — DFS để tính subtree sizes, tìm node mà max child subtree ≤ N/2. Sau khi remove centroid, recurse trên mỗi subtree với centroid riêng của nó.

Virtual tree (auxiliary tree): khi bài chỉ có một số "important" nodes và hỏi về paths giữa chúng. Build virtual tree với O(K log N) (K = số important nodes). Thêm LCA của mọi cặp adjacent nodes trong DFS order của SA.

**HLD với Non-Commutative Operations:**

HLD chuẩn: query path(u, v) bằng cách decompose thành chains. Với non-commutative operations (ví dụ: matrix product, string concatenation), phải chú ý hướng của query — path từ u lên LCA và từ LCA xuống v cần được combine đúng chiều.

HLD implementation với 2 SegTrees (một cho đường lên, một cho đường xuống) hoặc SegTree hỗ trợ reversed query.

**Hành động cụ thể:**

Implement centroid decomposition generalized cho pair-counting problems. Implement HLD với edge weights (không phải node weights). Làm 10 bài CF 2000–2300 tree.

---

### Chủ Đề 4.3 — Computational Geometry

**Tại sao geometry khó trong CP:**

Floating point errors tích lũy, degenerate cases (collinear points, zero-length segments), và không có good Python geometry library buổi contest.

**Nguyên tắc: Integer Arithmetic Whenever Possible:**

Thay vì `float`, dùng `int` với cross product và dot product. Cross product `(b-a) × (c-a) = (bx-ax)*(cy-ay) - (by-ay)*(cx-ax)` — integer, exact. Sign cho biết orientation (CCW, CW, collinear).

Khi nào phải dùng float: distance, angle — không tránh được. Dùng `Decimal` với độ chính xác cao hoặc accept epsilon comparison.

**Convex Hull:**

Graham scan: O(N log N). Sort theo polar angle từ leftmost point. Stack-based, pop khi cross product ≤ 0 (right turn).

Andrew's Monotone Chain: dễ implement hơn Graham, same complexity. Sort theo x rồi y. Build lower hull trái sang phải, upper hull phải sang trái.

**Line Intersection:**

Kiểm tra hai segments giao nhau: dùng cross product orientation tests. Không tính điểm giao nếu có thể (tránh float).

**Rotating Calipers:**

O(N) algorithm cho bài "diameter của convex polygon", "closest pair of convex polygon", "minimum width". Maintain một cặp "anti-podal" points và rotate cùng nhau.

**Hành động cụ thể:**

Implement Convex Hull (Monotone Chain) từ đầu với integer arithmetic. Implement segment intersection check. Làm 10 bài CF 1700–2000 geometry.

---

### Chủ Đề 4.4 — FFT & NTT

**Tại sao Python CP cần NTT thay vì FFT:**

FFT với float có precision issues — kết quả là float cần round về int, với N lớn có thể round sai. NTT (Number Theoretic Transform) là FFT mod prime, kết quả exact integer.

`998244353 = 119 × 2²³ + 1`: NTT-friendly prime (power-of-2 splitting), primitive root = 3. Dùng cho polynomial multiplication mod prime.

**Python NTT — Performance Concern:**

Pure Python NTT với N = 2¹⁷ = 131072: mỗi butterfly operation là Python loop → ~10⁷ iterations → TLE. Solutions:

- PyPy: 3–4x speedup, có thể đủ cho N ≤ 2¹⁵
- Batch computation với modular arithmetic tricks
- Khi problem cho phép: `numpy.fft.rfft` với careful rounding (risky)

Thực tế CP 2026: NTT trong Python thường TLE cho N > 10⁵ trên strict judges. Nếu bài yêu cầu NTT với N lớn → consider C++.

**Berlekamp-Massey:**

Tìm minimal LFSR (Linear Feedback Shift Register) cho một sequence. Application: nếu bài có sequence thỏa linear recurrence nhưng không cho biết recurrence → BM tìm recurrence, sau đó dùng matrix exponentiation hoặc Cayley-Hamilton để compute nhanh.

**Hành động cụ thể:**

Implement NTT + poly_multiply. Test với N = 2¹⁰ (nhỏ, chắc chắn không TLE). Hiểu khi nào Python NTT feasible. Làm 5 bài CF 2000–2300 polynomial.

---

### Chủ Đề 4.5 — Persistent Data Structures & Offline Algorithms

**Persistent Segment Tree:**

Mỗi update tạo new version bằng cách copy O(log N) nodes trên path từ root đến leaf (không copy toàn bộ tree). O(N log N) total nodes. Query trên version k: traverse tree của version k.

Applications:

- "K-th smallest in range [l, r]": dùng persistent SegTree trên sorted values, query = SegTree[r] - SegTree[l-1]
- "Historical queries" — answer query tại thời điểm t
- Offline version: có thể dùng merge sort tree thay vì persistent SegTree trong một số cases

**Mo's Algorithm:**

Offline range queries, sorted theo Mo's order: chia array thành blocks size √N. Sort queries: primary = block của left endpoint, secondary = right endpoint (alternating direction cho consecutive blocks để reduce movement).

Maintain current answer khi add/remove element từ current range. Total movement: O((N + Q)√N).

Mo's on trees: Flatten tree với Euler tour, apply Mo's trên tour. Cho path queries.

Mo's with rollback: khi "remove element" expensive, maintain history và rollback. O((N+Q)√N) vẫn đúng.

**Offline Divide & Conquer:**

Chia queries theo time dimension. Với queries ảnh hưởng bởi events trong [l, r], D&C trên events cho phép process efficiently. Pattern: CDQ (陈丹琦) divide and conquer.

**Hành động cụ thể:**

Implement persistent SegTree cho K-th smallest in range. Implement Mo's algorithm template. Làm 10 bài CF 2000–2400 offline/persistent.

---

### Chủ Đề 4.6 — Min-Cost Max-Flow & Advanced Matching

**MCMF (Min-Cost Max-Flow):**

Tìm max flow với minimum total cost. SPFA-based: augment along minimum cost path (shortest path trong cost graph). O(VE × flow) — có thể chậm. Potentials (Johnson's reweighting): maintain non-negative weights, dùng Dijkstra thay vì SPFA sau first iteration.

Successive shortest paths: augment dọc min-cost path, cập nhật residual graph. Hungarian algorithm là special case của MCMF.

**Assignment Problem / Hungarian Algorithm:**

O(N³) solution với DP hoặc auction algorithm. Trong CP: dùng MCMF hoặc standard Hungarian bằng DP. Biết khi nào bài là assignment problem (N workers, N jobs, minimize total cost).

**Hành động cụ thể:**

Implement MCMF với SPFA + potentials. Test: assignment problem, transportation problem. Làm 8 bài CF 2000–2400 MCMF.

---

## 8. Hệ Thống Kiểm Tra & Đo Lường

### 8.1 Recall Test Schedule — Protocol Đầy Đủ

Sau khi học mỗi chủ đề, theo dõi recall test theo lịch sau. Đây không phải suggestion — đây là bắt buộc nếu muốn retain long-term.

| Recall Test | Thời điểm | Tiêu chí Pass |
|---|---|---|
| Recall 1 | Ngay sau khi học xong | Implement trong 150% target time |
| Recall 2 | Hôm sau | Implement trong 120% target time |
| Recall 3 | 4 ngày sau | Implement trong 100% target time |
| Recall 4 | 11 ngày sau | Implement trong 80% target time |
| Recall 5 | 30 ngày sau | Implement trong target time, "mastered" |
| Maintenance | Mỗi 2 tháng | Implement trong target time |

Nếu fail bất kỳ recall test nào: reset về Recall 1. Không có shortcuts.

**Target Times — Bảng Đầy Đủ:**

| Algorithm/Pattern | Target Time (from blank) |
|---|---|
| Fast I/O template | 90 giây |
| BFS từ đầu | 3 phút |
| Iterative DFS (basic) | 4 phút |
| Iterative DFS (pre/post order) | 7 phút |
| Kahn's topological sort | 6 phút |
| Dijkstra + lazy deletion | 6 phút |
| Bellman-Ford | 5 phút |
| BIT (Fenwick Tree) | 5 phút |
| Iterative Segment Tree | 10 phút |
| Lazy Propagation Seg Tree | 15 phút |
| DSU + path compression + union by rank | 5 phút |
| Weighted DSU | 10 phút |
| KMP (failure function + search) | 8 phút |
| Z-function | 6 phút |
| Rolling Hash (double hashing) | 10 phút |
| LCA Binary Lifting (BFS-based) | 10 phút |
| Iterative Tarjan SCC | 12 phút |
| Bridges + Articulation Points | 10 phút |
| 2-SAT | 15 phút |
| HLD + Segment Tree | 20 phút |
| Dinic's Max Flow | 15 phút |
| Suffix Array O(N log²N) + Kasai | 20 phút |

### 8.2 Weekly Metrics Tracking

Mỗi cuối kỳ luyện, ghi lại 7 con số này vào một spreadsheet. Không review = không improve:

| Metric | Cách đo | Warning Signal |
|---|---|---|
| Problems attempted | Count từ CF/AtCoder profile | < 15/kỳ = không đủ volume |
| AC rate first try (no hints) | (AC without hints) / attempted | < 50% = quá khó hoặc prerequisite missing |
| Average time per problem (by difficulty) | Total time / problems | Không giảm sau 2 kỳ = không internalize |
| Hints needed | Count | > 40% = bài quá khó hoặc concept missing |
| Problems upsolve backlog | Count unresolved WA/TLE | > 10 = technical debt đang tích lũy |
| Contest rating change | CF/AtCoder delta | Negative 3 contests liên tiếp = re-evaluate strategy |
| Recall tests passed | Count / total due | < 80% = retention problem |

### 8.3 Giai Đoạn Assessment — Thời Điểm Chuyển Giai Đoạn

Không chuyển giai đoạn vì "đã học xong chủ đề" — chuyển khi đáp ứng tất cả:

**Chuyển từ GĐ1 sang GĐ2:**

- CF: đã tham gia ≥ 5 rated contests, rating ≥ 900
- Recall test: pass tất cả chủ đề GĐ1 trong target time
- Application: AC rate ≥ 55% trên bài CF 800–1100
- Mock: giải Div.3 A–C trong 45 phút không tra cứu

**Chuyển từ GĐ2 sang GĐ3:**

- CF: ≥ 10 rated contests, rating ≥ 1400
- Recall test: pass tất cả chủ đề GĐ2
- Application: AC rate ≥ 60% trên bài CF 1100–1500
- Mock: giải Div.2 A–C reliably trong 1 giờ

**Chuyển từ GĐ3 sang GĐ4:**

- CF: ≥ 15 rated contests, rating ≥ 1900
- Recall test: pass tất cả chủ đề GĐ3
- Application: AC rate ≥ 65% trên bài CF 1400–1800
- Mock: giải Div.1 A–B reliably, C thỉnh thoảng

---

## 9. Framework Giải Bài Chi Tiết

### 9.1 Quy Trình 7 Bước — Phiên Bản Kỹ Sư

**Bước 1 — READ: Đọc Với Mục Đích (3–5 phút)**

Đọc lần 1: hiểu narrative chung, skip examples.

Đọc lần 2: ghi chú *chính xác* từng constraint:

- N, M (và range của chúng) — đây gợi ý complexity target
- Range của values (âm? zero? modulo?)
- Time limit và memory limit (quan trọng với Python: 256MB = ~8×10⁶ Python objects)
- "Queries" hay "single case"? Nếu queries: T tests × something → complexity per test
- Special structure: "tree" (không phải "graph"), "sequence", "grid" → gợi ý cấu trúc dữ liệu

Viết lại bài bằng ngôn ngữ toán học: "Cho dãy a[], tìm...". Nếu không viết được → đọc lại.

Đọc examples: verify hiểu đề, không phải để "học từ example". Nếu không derive được output từ input → misunderstanding.

**Bước 2 — CLASSIFY: Thu Hẹp Solution Space (1–2 phút)**

Từ constraints, loại bỏ các complexity classes không possible:

```
N ≤ 10      → O(N!) hoặc O(2^N * something)
N ≤ 15      → O(2^N * N²) — Bitmask DP
N ≤ 20      → O(2^N * N) — Bitmask DP / meet-in-middle
N ≤ 100     → O(N³) — Floyd-Warshall, matrix power, flow
N ≤ 500     → O(N³) — DP, matching, min-cost flow
N ≤ 3000    → O(N²) — DP, naive BFS
N ≤ 10⁴    → O(N² / constant) — Bitset DP, O(N√N) tricky
N ≤ 10⁵    → O(N log² N) hoặc O(N √N)
N ≤ 3×10⁵  → O(N log N)
N ≤ 10⁶    → O(N log N) tight hoặc O(N)
N ≤ 10⁷    → O(N) only
```

Activate hypotheses từ keywords. Đây là danh sách keywords → patterns (phải thuộc lòng):

| Keyword trong đề | Pattern hypothesis |
|---|---|
| "shortest path", "minimum cost path" | BFS (unweighted) / Dijkstra / BF |
| "all pairs shortest path" | Floyd-Warshall |
| "spanning tree", "connect all nodes" | Kruskal / Prim (DSU) |
| "strongly connected", "reachability directed" | SCC (Tarjan) |
| "number of ways", "count", "mod 10⁹+7" | DP / Combinatorics |
| "subsequence", "subarray", "substring" | DP (LIS/LCS/KMP) |
| "increasing", "longest" | LIS |
| "range query", "range update" | BIT / SegTree |
| "tree", "root", "parent", "ancestor" | Tree DP / LCA / HLD |
| "N ≤ 20", "subset" | Bitmask DP |
| "prime", "divisor", "gcd" | Number Theory / Sieve |
| "sorting + greedy" | Exchange Argument Greedy |
| "binary search" (với "check" function) | Binary Search on Answer |
| "string matching", "pattern in text" | KMP / Z / Hash |
| "palindrome", "anagram" | String DP / Hash |
| "k-th", "order statistics" | SegTree / BIT offline |
| "flow", "matching", "assignment" | Max Flow / Dinic's |
| "maximum", "minimum" với "constraint" | LP / Greedy / DP |
| "digits", "number of integers" | Digit DP |

**Bước 3 — BRUTE FORCE: Xây Oracle (5–10 phút)**

Viết solution đúng với complexity tệ nhất. Mục đích không phải để submit — mà để:

1. Verify bạn hiểu đúng đề (chạy trên examples)
2. Có oracle để stress test solution tối ưu
3. Đôi khi brute force với N nhỏ *là* solution (đừng over-engineer)

Nếu không viết được brute force → bạn chưa hiểu đề. Không được bỏ qua bước này.

**Bước 4 — OPTIMIZE: Tìm Solution Tối Ưu (15–30 phút)**

Systematic optimization questions — hỏi theo thứ tự:

*Q1: Phần nào của brute force được tính lặp lại?*
→ Cache nó: memoization, precomputation, prefix arrays.

*Q2: Có monotone property không?*
→ Binary search: nếu answer X valid thì X+1 valid (hoặc ngược lại).

*Q3: Có overlapping subproblems không?*
→ DP: định nghĩa state, transition, base case.

*Q4: Có thể process theo một thứ tự đặc biệt không?*
→ Greedy: sorted by some key, process từng bước.

*Q5: Có structure trong data không? (sorted, tree, graph)*
→ Binary search trên sorted, BFS/DFS trên graph, traversal trên tree.

*Q6: Có constraint nào chưa dùng không?*
→ Thường đây là key. "Values ≤ 100" → có thể enumerate values. "N ≤ 20" → bitmask. "Tree" → có O(N) tree algorithms.

*Q7: Nếu biết answer = X, verify được không?*
→ Binary search on answer.

Khi stuck sau 20 phút: viết ra trên giấy *mọi thứ* bạn biết về bài — constraints, observations, failed approaches. Đôi khi việc viết ra trigger insight. Nếu vẫn stuck: move on, làm bài khác trong contest.

**Bước 5 — EDGE CASES: Trước Khi Code (3 phút)**

Liệt kê *trước khi code*, không phải sau. Vì edge cases ảnh hưởng đến implementation decisions:

- N = 0, N = 1 (empty / single element)
- N = maximum (test performance)
- Tất cả phần tử giống nhau
- Đã sorted tăng dần / giảm dần
- Tất cả phần tử = 0 / = MAX_VALUE / = -MAX_VALUE
- Answer = 0 (no solution exists)
- Answer = N (all elements valid)
- Disconnected graph
- Single-node tree, chain tree, star tree, perfect binary tree
- Graph với self-loops / multi-edges
- Input với negative numbers khi không mong đợi
- Overflow: a × b với a, b ~ 10⁹ → a×b ~ 10¹⁸ (OK với Python, cần check với C++)

**Bước 6 — IMPLEMENT: Có Hệ Thống (10–30 phút tùy bài)**

Thứ tự bắt buộc:

1. Template I/O (không bao giờ skip)
2. Đọc input, verify số lượng variables
3. Stub ra structure chính (function names, comments)
4. Implement từ outer vào inner (main logic → helper functions)
5. Handle edge cases đã identify ở Bước 5

Không optimize premature: không thay thế clear code bằng micro-optimization trước khi verify correctness. Comment TODO cho những chỗ có thể tối ưu sau.

Naming discipline: biến tên rõ ràng ngay cả trong contest. `dist` không phải `d2`, `adj` không phải `g`. Tiết kiệm debugging time gấp đôi thời gian gõ thêm.

**Bước 7 — TEST & VALIDATE (3–5 phút)**

Test theo thứ tự:

1. Examples trong đề (phải pass tất cả)
2. Edge cases từ Bước 5
3. Tự sinh test case nhỏ và verify bằng tay
4. Stress test: nếu còn thời gian, chạy brute force vs solution trên random inputs

Trước khi submit: đọc lại output format. "Print on separate lines" vs "space-separated". "Yes"/"No" vs "YES"/"NO" (CF case-sensitive). Trailing newline (thường OK).

Python-specific checks:

- Template I/O đã setup chưa? (`input = sys.stdin.readline`)
- Output dùng `sys.stdout.write` không?
- Recursion depth có vấn đề không? (nếu có DFS đệ quy → đổi sang iterative)
- Có vòng lặp Python thuần nặng không? → thử PyPy nếu platform có

### 9.2 Time Management Trong Contest

**Allocate Time Trước Khi Làm:**

Với CF Div.2 (2 giờ, 5–6 bài):

- A, B: max 10 phút mỗi bài (nếu > 10 phút → bài này không phải A/B level với mình)
- C: 15–25 phút
- D: 30–45 phút
- E+: remaining time

Nếu stuck ở bài i > 15 phút: check xem bài i+1 có dễ hơn không. Đừng bị "sunk cost" — 30 phút đã bỏ vào bài C không phải lý do tiếp tục nếu D dễ hơn.

**Decision Points:**

- Stuck sau 15 phút, không có idea gì → move on
- Stuck sau 30 phút, có partial idea nhưng chưa hoàn toàn → note lại, move on, quay lại
- Có solution nhưng TLE → submit trước, optimize sau (partial score trên một số platforms)
- WA không biết tại sao sau 10 phút debug → không random fix, đọc lại đề, check edge cases

### 9.3 Pattern Recognition Heuristics — Checklist Nhanh

Khi nhìn bài mới và không nhận ra pattern ngay, chạy qua checklist này theo thứ tự, dừng lại ở cái đầu tiên "match":

```
□ Có graph ẩn không? (nodes là gì? edges là gì?)
□ Có optimal substructure không? (solve bài nhỏ giúp bài lớn?)
□ Có monotone property không? (binary search?)
□ Có thứ tự xử lý tối ưu không? (greedy?)
□ Có repeated queries trên static data không? (precompute?)
□ Có range operations không? (BIT/SegTree?)
□ Có string structure không? (KMP/Z/Hash?)
□ Có constraint N ≤ 20 + "subset"? (bitmask?)
□ Có "chia các nhóm" không? (DSU? bipartite?)
□ Có "đếm" với modulo? (combinatorics + DP?)
□ Có "tìm giá trị" mà "check" dễ? (binary search on answer?)
```

Nếu không match sau checklist → bài mới pattern, đọc kỹ hơn, hoặc bài level cao hơn hiện tại.

---

## 10. Hệ Thống Meta-Learning & Spaced Repetition

### 10.1 Problem Journal — Template Chi Tiết Hoàn Chỉnh

Mỗi bài giải (pass hay fail) phải có entry. Đây là cơ chế học chính. Không làm = không tiến bộ bền vững.

```
╔══════════════════════════════════════════════════════════════╗
║                    PROBLEM JOURNAL ENTRY                     ║
╠══════════════════════════════════════════════════════════════╣
║ ID:        [CF 1234D / ABC250F / LQDOJ_xxx]                  ║
║ Date:      YYYY-MM-DD                                        ║
║ Platform:  CF / AtCoder / VNOI / LQDOJ                       ║
║ Difficulty:[CF rating / ABC level / subjective 1-10]         ║
╠══════════════════════════════════════════════════════════════╣
║ TIME BREAKDOWN                                               ║
║   Read + understand:  ___ phút                               ║
║   Think + approach:   ___ phút                               ║
║   Implement:          ___ phút                               ║
║   Debug:              ___ phút                               ║
║   Total:              ___ phút                               ║
╠══════════════════════════════════════════════════════════════╣
║ RESULT                                                       ║
║   □ AC lần đầu    □ AC sau ___ WA    □ Nhìn hint (khi nào?)  ║
║   □ Đọc editorial □ Chưa giải được (upsolve)                 ║
╠══════════════════════════════════════════════════════════════╣
║ APPROACH SUMMARY (2-3 câu, không có code)                    ║
║   ...                                                        ║
╠══════════════════════════════════════════════════════════════╣
║ PRIMARY PATTERN:  [DP / Graph / Math / String /DataStructure]║
║ SUB-PATTERN:      [LIS / Dijkstra / Digit DP /KMP / BIT /...]║
║ TECHNIQUE COMBO:  [nếu kết hợp nhiều techniques]             ║
╠══════════════════════════════════════════════════════════════╣
║ KEY INSIGHT (1 câu)                                          ║
║   Điều quan trọng nhất cần nhận ra để giải bài này:          ║
║   ...                                                        ║
╠══════════════════════════════════════════════════════════════╣
║ CONSTRAINT THAT MATTERED                                     ║
║   Constraint nào gợi ý solution? Tại sao?                    ║
║   ...                                                        ║
╠══════════════════════════════════════════════════════════════╣
║ MISTAKES MADE (nếu có WA/TLE)                                ║
║   1. [Mô tả mistake] → [Root cause] → [Fix] → [Prevent]      ║
║   2. ...                                                     ║
╠══════════════════════════════════════════════════════════════╣
║ EDGE CASES (thực tế gặp hoặc potential)                      ║
║   - ...                                                      ║
╠══════════════════════════════════════════════════════════════╣
║ PYTHON-SPECIFIC NOTES                                        ║
║   I/O strategy used: [readline / buffer.read / FastScanner]  ║
║   Memory concern: [yes/no, why]                              ║
║   PyPy vs CPython: [dùng cái nào, tại sao]                   ║
║   Python-specific optimization: [nếu có]                     ║
╠══════════════════════════════════════════════════════════════╣
║ GENERALIZATION                                               ║
║   Pattern này áp dụng được cho dạng bài nào khác?            ║
║   Variant nào của pattern này chưa gặp?                      ║
╠══════════════════════════════════════════════════════════════╣
║ RECALL SCHEDULE                                              ║
║   Review 1: [Date +1]   Status: □                            ║
║   Review 2: [Date +4]   Status: □                            ║
║   Review 3: [Date +11]  Status: □                            ║
║   Review 4: [Date +30]  Status: □                            ║
║   Mastered: □           Date: ____                           ║
╚══════════════════════════════════════════════════════════════╝
```

### 10.2 Spaced Repetition Protocol — Đầy Đủ

**Cho Algorithms (Recall Test):**

Mỗi algorithm cần được implement lại từ đầu (không nhìn code cũ, không tra tài liệu) theo schedule:

- D+0: học, implement với reference
- D+1: implement từ đầu không nhìn — nếu fail: về D+0, học lại
- D+4: implement trong target time — nếu chậm hơn 20%: back to D+1
- D+11: implement nhanh và clean — pass = "good"
- D+30: final check — pass = "mastered"
- Maintenance: mỗi 60 ngày, random pick 5 algorithms, implement — nếu fail bất kỳ cái nào: reset schedule của cái đó

**Cho Problem Patterns (Application Test):**

Mỗi pattern sau khi học: giải 3 bài mới (không xem trước) dùng pattern đó. Sau D+7: giải thêm 3 bài mới không xem trước. Sau D+30: 3 bài mới. Track: tỉ lệ nhận ra pattern đúng tăng theo thời gian không?

**Cho Contest Analysis (Review):**

Sau mỗi contest: trong 24 giờ, upsolve tất cả bài AC lần đầu không (trong contest thực). Sau 48 giờ: đọc editorial của bài khó hơn level hiện tại (exposure). Sau 1 tuần: re-solve một bài từ contest không nhìn lại code cũ.

### 10.3 Pattern Library — Cách Xây Dựng Và Duy Trì

**Cấu Trúc Pattern Library:**

Tạo file `notes/patterns/[pattern_name].md` cho mỗi pattern. Template:

```markdown
# [Pattern Name]

## Nhận Dạng
Keywords trong đề thường thấy:
- ...
Constraint shapes:
- ...
Bài này "trông như" gì?

## Core Idea
[1-2 câu mô tả idea chính]

## Khi Nào Apply
✓ Apply khi: ...
✗ Không apply khi: ...

## Complexity
Time: O(...)
Space: O(...)

## Python Notes
- Dùng [library/module] nào?
- Cạm bẫy Python-specific nào?
- PyPy hay CPython?

## Examples
- [CF Problem ID]: [tại sao đây là pattern này]
- [CF Problem ID]: [variant nào của pattern]
- [CF Problem ID]: [combination với pattern khác]

## Common Mistakes
1. ...
2. ...

## Variants
- Variant A: [khi nào]
- Variant B: [khi nào]
```

Pattern library không phải để đọc trước khi thi — nó là *search index*. Khi gặp bài mới và "nó trông giống cái gì đó mình đã thấy" → search trong pattern library để refresh.

### 10.4 Contest Review Protocol — Sau Mỗi Contest

**Trong 1 giờ sau contest:**

- Upsolve tất cả bài WA (có partial implementation, dễ fix nhất)
- Ghi lại time allocation thực tế: bài A mất bao lâu, bài B, C, ...
- Ghi lại "turning points": lúc nào stuck, lúc nào breakthrough

**Trong 24 giờ sau contest:**

- Upsolve tất cả bài không giải được
- Đọc editorial của bài tiếp theo (harder level) — không cần implement, chỉ đọc
- Tạo journal entries cho tất cả bài

**Trong 1 tuần sau contest:**

- Implement lại từ đầu (từ blank, không nhìn code cũ) 2-3 bài quan trọng nhất
- Identify ONE specific weakness: "Tôi cần cải thiện [X]" — không được vague
- Target X tuần tiếp theo vào weakness đó

**Quarterly review:**
Nhìn lại 3 tháng vừa qua:

- Rating trend: tăng consistently hay plateau?
- Patterns most commonly missed: cái gì mình consistently fail nhận ra?
- Time per problem trend: có giảm không?
- Python-specific TLEs: có giảm không?

---

## 11. Tài Nguyên Chọn Lọc Theo Giai Đoạn

### 11.1 Giai Đoạn 1 — Nền Móng

**Problem Sources (theo thứ tự ưu tiên):**

*Codeforces:* Filter: Rating 800–1200, các tags: implementation, sortings, binary search, greedy, math. Làm từ newest về oldest để tránh "overused problems" mà nhiều người đã biết solution.

*CSES Problem Set (cses.fi/problemset):* Làm theo thứ tự: Introductory (10 bài), Sorting and Searching (35 bài). Đây là bài cổ điển, chất lượng cao, không có random garbage.

*AtCoder ABC:* A, B, C từ ABC250 trở đi. ABC có quality control tốt hơn CF về đề bài.

*VNOI/LQDOJ:* Mục "Dễ" và "Trung bình" trong các topic cơ bản.

**Reference (chỉ khi cần, không đọc từ đầu):**

- Python docs: `collections`, `bisect`, `heapq`, `itertools`, `math` — đọc *toàn bộ* API, không chỉ examples. Mỗi module ~30 phút để đọc hết. Worth it.
- Real Python: bài về Python internals (list implementation, dict implementation) — hiểu mechanism, không phải chỉ interface.
- cp-algorithms.com: tham khảo khi cần verify algorithm — không phải textbook đọc tuần tự.

**Tránh:**

- Tutorial "nhập môn CP" dài 50+ trang — quá chậm và passive
- Video tutorial cho every topic — dùng cho concepts khó hình dung, không phải thay thế practice
- Đọc code solutions của người khác trước khi tự giải — loại bỏ struggle, giảm retention

### 11.2 Giai Đoạn 2 — Xây Dựng Kỹ Năng

**Problem Sources:**

*Codeforces:* CF Div.2 virtual contests (target toàn bộ A–E). Filter 1100–1600 rating cho topic practice. CF EDU section: Segment Tree, Graphs courses — structured với editorial kèm.

*CSES:* Graph Algorithms (36 bài), Dynamic Programming (19 bài), Range Queries (15 bài). Đây là bộ bài tốt nhất cho foundation — không bỏ qua.

*AtCoder ABC:* D, E từ ABC250+. AtCoder ARC: A, B.

*VNOI/LQDOJ:* Topic-specific problem sets theo từng chủ đề Giai đoạn 2. VNOI có nhiều bài HSG cũ chất lượng cao.

**Reference:**

- cp-algorithms.com: Graphs, DP, Range Trees — đọc khi cần hiểu algorithm, không phải để lấy code
- "Competitive Programmer's Handbook" (Laaksonen): Chương 7–15, 19. Free PDF. Readable trong 2–3 tuần.
- KACTL (KTH Algorithm Competition Template Library): xem implementations chuẩn — đặc biệt hữu ích cho verify implementation của mình

**Communities:**

- Codeforces blog: đọc educational posts, tránh drama
- VNOI wiki (wiki.vnoi.info): tiếng Việt, thuật toán cổ điển, nhiều editorial bài Việt Nam
- VNOI Discord: cộng đồng active, hỏi đáp technical

### 11.3 Giai Đoạn 3 — Nâng Cao

**Problem Sources:**

*Codeforces:* CF Div.1 virtual (A–C). CF Div.2 D, E (1700–2100 rating). Đặc biệt tập trung vào CF Edu Graph và String courses.

*CSES:* Tree Algorithms (16 bài), String Algorithms (17 bài), Advanced Techniques (15 bài) — hoàn thành toàn bộ CSES problem set là milestone ý nghĩa.

*AtCoder:* ARC B, C (Algo Rating 1200–1800). ABC E, F.

*VNOI:* Kho bài HSG Quốc gia cũ. Bài VOI (Vietnam Olympiad in Informatics) cũ. Những bài này thường có editorial tiếng Việt kèm theo.

*LibreOJ (loj.ac):* Bài Chinese competitive programming — khó và chất lượng. Nhưng editorial thường chỉ bằng tiếng Trung.

**Reference:**

- IOI 2018–2025 editorials: high-quality explanations cho bài level cao
- "Competitive Programming 3" (Halim & Halim): Chapter 4+ cho advanced algorithms
- Papers gốc: SA-IS paper (Nong et al.), Dinic's paper — khi cần hiểu sâu
- Codeforces blogs của neal_wu, Um_nik, tourist: educational posts về techniques

### 11.4 Giai Đoạn 4 — Huyền Thoại

**Problem Sources:**

*Codeforces:* CF Div.1 B–D (2000–2400). Div.1 virtual với timer keats.

*AtCoder:* AGC (AtCoder Grand Contest) A–C. ARC C, D.

*IOI:* IOI 2019–2025 problems. Shortlisted problems (available công khai).

*ICPC:* ICPC Regional Asia Hanoi/Ho Chi Minh. ICPC World Finals problems.

*Tìm bài specific:* Tìm bài theo technique (centroid decomposition, suffix automaton, ...) trên CF tag hoặc clist.by.

**Community & Research:**

- Read CF blogs của top competitors (tourist, Um_nik, Petr, neal_wu) về techniques mới
- AtCoder editorial (tiếng Nhật, nhưng thường có English version hoặc Google Translate đủ)
- Competitive programming Discord servers: CP Discord, AtCoder Discord — hỏi về specific techniques

---

## 12. Cấu Trúc Luyện Tập Hàng Ngày

### 12.1 Cấu Trúc Một Buổi Luyện Tập Điển Hình

Không phải "học thứ mấy thì làm gì" — mà là "một buổi luyện tập tốt trông như thế nào". Adapt vào schedule của bạn.

**Buổi ngắn (60–90 phút, dùng cho ngày bận):**

- 10 phút: Recall test ngẫu nhiên 1–2 algorithm (theo schedule spaced repetition)
- 50–70 phút: 2–3 bài ở vùng tối ưu (rating [R, R+200])
- 10 phút: Journal entry cho bài khó nhất

**Buổi dài (2.5–3 giờ, dùng cho ngày rảnh):**

- 15 phút: Recall test 2–3 algorithms
- 90 phút: 4–6 bài practice (mix: 2 bài vùng comfort [R-100, R], 2–3 bài vùng stretch [R, R+300], 1 bài very hard [R+300+] không nhất thiết giải được)
- 30 phút: Upsolve backlog (bài WA hoặc nhìn hint từ buổi trước)
- 15 phút: Journal entries + review

**Buổi contest (2–3 giờ):**

- CF virtual contest hoặc AtCoder virtual: đặt timer, full simulation
- Sau contest: immediate upsolve của bài WA

**Buổi editorial (45 phút, 1–2 lần/tuần):**

- Chọn 1–2 bài từ "harder than current level" (không phải tự giải được)
- Đọc editorial, hiểu approach
- Implement từ editorial description (không copy code)
- Đây là "exposure" — không cần solve, chỉ cần understand

### 12.2 Thời Gian Tối Thiểu vs Tối Ưu

| Schedule | Thời gian/tuần | Tiến độ ước tính | Phù hợp |
|---|---|---|---|
| Minimal viable | 8–10 giờ | CF: ~50–100 rating/tháng | Người đi làm full-time |
| Steady growth | 15–18 giờ | CF: ~100–200 rating/tháng | Sinh viên với coursework |
| Intense | 25–30 giờ | CF: ~200–300 rating/tháng | Focused training period |
| Full-time | 40+ giờ | CF: ~300+ rating/tháng | Chuẩn bị ICPC/IOI |

Lưu ý: "thời gian" phải là *focused* practice — không phải ngồi trước máy tính 40 giờ trong khi scrolling. 8 giờ focused tốt hơn 20 giờ distracted.

### 12.3 Nguyên Tắc Quản Lý Thời Gian Khi Làm Bài

**Per-problem time budget:**

- Đặt timer trước khi làm: Giai đoạn 1: 25 phút/bài, Giai đoạn 2: 35 phút/bài, Giai đoạn 3: 50 phút/bài
- Khi hết timer và có significant progress → thêm 50% time một lần duy nhất
- Khi hết extended time → dừng, note observation, tìm hint nhỏ nhất, set aside để xem editorial sau buổi

**Hint ladder (không nhảy trực tiếp sang editorial):**

1. Level 0 (tự làm): tối thiểu 15 phút struggle trước khi nhìn hint bất kỳ
2. Level 1 (tag hint): chỉ nhìn tag của bài — đủ để biết pattern family
3. Level 2 (approach hint): đọc 1–2 câu đầu editorial (approach) — không đọc full
4. Level 3 (editorial): đọc full editorial — nhưng không nhìn code
5. Level 4 (code hint): nhìn code chỉ khi implementation có specific technical challenge không rõ

Thời gian giữa mỗi level: ít nhất 15 phút struggle sau khi nhận hint trước khi lên level tiếp.

---

## 13. Những Lỗi Tư Duy & Anti-Patterns

### 13.1 Lỗi Trong Quá Trình Học

**Anti-pattern: "Tutorial farming"**

Triệu chứng: đọc 5 tutorials về segment tree nhưng chỉ làm 3 bài. Cảm giác "đang học" nhưng thực ra chỉ consuming. Neural pathway cần được *activated bởi struggle*, không phải bởi passive reading.

Liều thuốc: Ratio phải là 1 giờ đọc → 4 giờ làm bài. Nếu ratio ngược lại → immediately stop reading, mở CF.

**Anti-pattern: "Comfort zone farming"**

Triệu chứng: mỗi ngày làm 5 bài CF 800 và AC tất cả, cảm thấy productive. Nhưng rating không tăng sau 2 tháng. Không có growth mà không có struggle.

Liều thuốc: Ít nhất 1/3 số bài mỗi buổi phải ở stretch zone [R+100, R+300]. Accept tỉ lệ fail cao hơn là điều kiện của growth.

**Anti-pattern: "Editorial dependency"**

Triệu chứng: stuck 10 phút → immediately open editorial. Bài giải được nhưng không internalize. Sau 1 tuần không nhớ approach.

Liều thuốc: Hard rule — tối thiểu 15 phút tự làm trước hint bất kỳ. Track: mỗi lần nhìn hint trước 15 phút, ghi vào một "discipline log". Nếu > 3 lần/ngày → có vấn đề cần address.

**Anti-pattern: "No review"**

Triệu chứng: WA → fix → AC → move on. Không bao giờ hỏi "tại sao WA? Pattern nào của mistake này?"

Liều thuốc: Mỗi WA phải có 1 câu ghi chú: "WA vì [X], fix bằng [Y], tránh bằng [Z] lần sau." 30 giây. Không có exception.

**Anti-pattern: "Implementation over thinking"**

Triệu chứng: đọc đề 2 phút → bắt đầu code ngay. Code 30 phút → approach sai → restart. Tổng mất 45 phút cho bài 15 phút.

Liều thuốc: Không được bắt đầu code trước khi: (1) có thể giải thích approach bằng lời nói, (2) biết complexity, (3) verify approach đúng trên example nhỏ tay.

### 13.2 Lỗi Trong Contest

**Anti-pattern: "Problem difficulty bias"**

Triệu chứng: nhìn bài C và nghĩ "chắc mình không giải được" → skip → bài C hóa ra dễ với mình. Mất 30 phút penalty.

Liều thuốc: Phải đọc *statement* của mọi bài trước khi quyết định skip. Đọc không phải solve — chỉ đủ để biết "bài này có trong knowledge base của mình không?"

**Anti-pattern: "Premature submission"**

Triệu chứng: code xong → submit ngay không test → WA → -50 rating. Đây là worst ROI của CP.

Liều thuốc: Protocol bất khả kháng: (1) chạy examples, (2) check 3 edge cases, (3) đọc output format, (4) mới submit. Tổng thời gian: 3 phút. Giá trị: tránh WA penalty.

**Anti-pattern: "Sunk cost fallacy"**

Triệu chứng: đã code 40 phút theo approach sai, biết sai nhưng tiếp tục cố vì "đã đầu tư rồi". Mất thêm 20 phút approach sai = mất 60 phút tổng.

Liều thuốc: Khi stuck trong debug > 15 phút mà không tìm được bug → rất có thể approach sai, không phải implementation bug. Bước ra: đọc lại đề, reconsider approach từ đầu. 5 phút reconsider tốt hơn 20 phút chết trong sai lầm.

**Anti-pattern: "Ignoring easy problems"**

Triệu chứng: bỏ bài A/B để focus vào C, D "interesting" hơn. A và B dễ nhưng cho cùng points.

Liều thuốc: Chiến lược cơ bản nhất của CF: A và B *phải* được giải đầu tiên, không có exception. Sau A và B → mới đến quyết định C vs D.

### 13.3 Lỗi Python-Specific

**Anti-pattern: "CPython khi PyPy available"**

Triệu chứng: submit CPython trên CF dù PyPy có. Không có lý do gì để làm vậy nếu bài không yêu cầu CPython.

Liều thuốc: Default là PyPy. Chỉ dùng CPython khi: bài explicitly yêu cầu, hoặc có library chỉ available trên CPython.

**Anti-pattern: "Float infinity trong hot paths"**

Triệu chứng: `dist = [float('inf')] * n`, compare float trong loop Dijkstra. Float comparison chậm hơn int do type checking và NaN handling.

Liều thuốc: `INF = 1 << 60` cho integer infinity. Nhanh hơn, không có edge case với NaN hay Inf arithmetic.

**Anti-pattern: "Deep recursion"**

Triệu chứng: DFS recursive với N = 10⁵ → RecursionError hoặc segfault. Đã từng xảy ra trong contest → panic.

Liều thuốc: Rule tuyệt đối — không có DFS recursive trong solution CP. Chỉ iterative. Threading wrapper chỉ là last resort.

**Anti-pattern: "String concatenation trong loop"**

Triệu chứng: `result += str(x)` trong loop N lần. Python string là immutable — mỗi `+=` tạo string mới. O(N²) total.

Liều thuốc: `parts = []`, `parts.append(str(x))`, `''.join(parts)` sau loop. O(N). Không có exception.

**Anti-pattern: "Không measure I/O bottleneck"**

Triệu chứng: TLE → tối ưu algorithm thêm → vẫn TLE → không nghĩ đến I/O. Thực ra I/O là bottleneck.

Liều thuốc: Khi TLE, kiểm tra theo thứ tự: (1) đổi CPython → PyPy (nếu chưa), (2) đổi I/O sang `buffer.read()`, (3) kiểm tra complexity của algorithm. Đừng bắt đầu từ (3).

**Anti-pattern: "list như queue trong BFS"**

Triệu chứng: `queue = [start]`, `u = queue.pop(0)`. BFS đúng logic nhưng O(N) per pop → O(N²) total.

Liều thuốc: BFS phải dùng `collections.deque`. `popleft()` là O(1), không phải O(N). Không có exception.

---

## 14. Phụ Lục Kỹ Thuật

### 14.1 Constraint → Algorithm Decision Tree

```
N ≤ 10
  └─ O(N!) backtracking hoặc O(2^N * N²) bitmask

N ≤ 15–20
  └─ Bitmask DP: O(2^N * N)
  └─ Meet-in-middle: O(2^(N/2) * N)

N ≤ 100
  └─ O(N³): Floyd-Warshall, matrix multiplication, DP 3D
  └─ O(N⁴) tight: matrix chain DP
  └─ Flow với small V

N ≤ 400–500
  └─ O(N³): DP, matching, min-cost flow

N ≤ 3000
  └─ O(N²): most DP, naive graph algorithms

N ≤ 10⁴ (10,000)
  └─ O(N² / 64): bitset optimization
  └─ O(N * sqrt(N)): sqrt decomposition
  └─ O(N²) tight với small constant

N ≤ 10⁵ (100,000)
  └─ O(N log² N): HLD + SegTree, merge sort tree
  └─ O(N * sqrt(N)): Mo's algorithm

N ≤ 2–3 × 10⁵
  └─ O(N log N): sort + algorithms, SegTree, BIT, Dijkstra

N ≤ 10⁶
  └─ O(N log N) tight với constant phải nhỏ
  └─ O(N) linear algorithms

N ≤ 10⁷
  └─ O(N) only (PyPy), hoặc O(N) C-backed (CPython)

N ≤ 10¹⁸
  └─ O(log N): binary exponentiation, matrix power
  └─ O(sqrt(N)): Pollard rho, trial division
```

### 14.2 Algorithm Selection — Bảng Tổng Hợp

| Bài toán | Algorithm | Complexity | Python feasibility |
|---|---|---|---|
| Shortest path, unweighted | BFS | O(V+E) | ✅ |
| Shortest path, non-neg weights | Dijkstra + heapq | O(E log V) | ✅ |
| Shortest path, negative weights | Bellman-Ford | O(VE) | ⚠️ N≤10³ |
| All-pairs shortest path | Floyd-Warshall | O(V³) | ⚠️ N≤500 |
| Minimum spanning tree | Kruskal + DSU | O(E log E) | ✅ |
| Dynamic connectivity | DSU | O(α(N)) | ✅ |
| Topological sort | Kahn's / DFS post | O(V+E) | ✅ |
| SCC | Tarjan iterative | O(V+E) | ✅ |
| Bipartite check | BFS 2-coloring | O(V+E) | ✅ |
| Max flow | Dinic's | O(V²E) | ⚠️ nhỏ thôi |
| 2-SAT | SCC + topo | O(V+E) | ✅ |
| Sort | Python built-in (Timsort) | O(N log N) | ✅ |
| Binary search | bisect module | O(log N) | ✅ |
| Range sum query static | prefix sum + accumulate | O(N) build | ✅ |
| Point update + range query | BIT | O(log N) | ✅ |
| Range update + range query | Lazy SegTree | O(log N) | ✅ |
| Static RMQ | Sparse Table | O(1) query | ✅ |
| LCA | Binary Lifting (BFS) | O(log N) | ✅ |
| Path queries on tree | HLD + SegTree | O(log² N) | ✅ |
| Subtree queries | Euler tour + BIT | O(log N) | ✅ |
| Pattern matching | KMP / Z / Hash | O(N+M) | ✅ |
| Suffix operations | Suffix Array | O(N log² N) | ✅ N≤2×10⁵ |
| LIS | bisect + DP | O(N log N) | ✅ |
| Knapsack 0/1 | DP 1D reverse | O(NW) | ⚠️ W nhỏ |
| Bitmask DP | DP on subsets | O(2^N * N) | ✅ N≤20 |
| Digit DP | Memoized DP | O(D * states) | ✅ |
| Convex Hull Trick | Deque / Li Chao | O(N) / O(N log N) | ✅ |
| Polynomial multiply | NTT | O(N log N) | ⚠️ PyPy N≤2¹⁵ |
| Primality test (large N) | Miller-Rabin | O(k log² N) | ✅ |
| Integer factorization | Pollard rho | O(N^(1/4)) | ✅ |

### 14.3 Python Performance Quick Reference

| Situation | What to do | Why |
|---|---|---|
| BFS cần queue | `from collections import deque` | `popleft()` O(1) vs `pop(0)` O(N) |
| Cần boolean array N=10⁷ | `bytearray(N)` | 1 byte/elem vs 28 bytes/elem (list[bool]) |
| Cần sieve N=10⁷ | `bytearray` + slice assignment | No Python loop, C-level memset-like |
| Cần int array N=10⁶ | `array('l', [0]*N)` | 8 bytes/elem vs 28 bytes/elem |
| Cần object pool với nhiều objects | `__slots__` | Removes `__dict__` overhead ~50% memory |
| Loop đơn giản over list | List comprehension | JIT-friendly, C-backed evaluation |
| Aggregate over iterable | `sum()`, `max()`, `min()` | C-backed, không có Python loop |
| Sort stable multi-key | `key=lambda x: (k1, k2)` | Schwartzian transform, không cần `cmp_to_key` |
| Pow với mod | `pow(a, b, mod)` | Built-in binary exponentiation O(log b) |
| Infinity | `INF = 1 << 60` | Integer, không phải float |
| Input N > 2×10⁵ | `sys.stdin.buffer.read().split()` | 1 syscall, C-level split |
| Output N results | `'\n'.join(map(str, results))` | 1 write call |
| Recursion depth issue | Iterative với explicit stack | No frame overhead, no limit |
| Recursion depth issue (fallback) | `threading.stack_size(64MB)` | Larger OS stack |
| Attribute access in hot loop | Local alias `f = obj.method` | Avoids attribute lookup each iteration |
| Global variable in hot loop | Move into function scope | Local lookup faster than global |

### 14.4 Pattern Recognition Cheat Sheet

| Keyword / Signal trong Đề | Hypothesis Đầu Tiên |
|---|---|
| "shortest path", "min steps" | BFS (unweighted) hoặc Dijkstra |
| "min cost path", "weighted" | Dijkstra hoặc Bellman-Ford |
| "connect all", "spanning" | Kruskal + DSU |
| "strongly connected", "reachable both ways" | SCC Tarjan |
| "bridge", "cut vertex" | Bridge/AP algorithm |
| "satisfiability", "implication" | 2-SAT |
| "flow", "capacity", "matching" | Max flow Dinic's |
| "assignment", "min total cost" | MCMF hoặc Hungarian |
| "merge groups", "union", "incremental edges" | DSU |
| "range sum/min/max query" + update | BIT / Segment Tree |
| "range update" + range query | Lazy Segment Tree |
| "range query static" + O(1) | Sparse Table (idempotent op) |
| "K-th smallest" trong range | Persistent SegTree / BIT offline |
| "LCA", "path in tree" | Binary Lifting |
| "path query" with update | HLD + SegTree |
| "subtree query" | Euler tour + BIT |
| "count pairs in tree" | Centroid Decomposition |
| "number of ways", "count" + mod | DP + Combinatorics |
| "subsequence", "subarray" | DP (LIS/LCS/Knapsack) |
| "interval", "range" + DP | Interval DP |
| "N ≤ 20" + subset/bitmask | Bitmask DP |
| "digit", "integers in [L,R]" | Digit DP |
| "line", "linear function" trong DP | CHT / Li Chao Tree |
| "greedy" + provable exchange | Greedy |
| "sort + pick" | Greedy (Exchange Argument) |
| "check if X valid" + monotone | Binary Search on Answer |
| "pattern in text", "substring match" | KMP / Z-function |
| "hash", "compare substrings" | Rolling Hash |
| "distinct substrings", "suffix" | Suffix Array |
| "prime", "factor", "gcd" | Number Theory / Sieve |
| "modulo" + "count" | Modular Arithmetic + DP |
| "palindrome" | String DP / Hash / Manacher |
| "rectangle query" on grid | 2D Prefix Sum |
| "range add" + offline | Difference Array |
| "offline queries" + range | Mo's Algorithm |
| "queries at different times" | Persistent Data Structure |

---

*Lộ trình này là công cụ sống — không phải document đọc một lần. Revisit khi đạt milestone, update observations cá nhân, và điều chỉnh khi thực tế luyện tập cho thấy điều gì đó không work cho bạn cụ thể.*

*Mục tiêu cuối không phải là rating — rating là proxy. Mục tiêu thực sự là: nhìn vào bất kỳ bài CP nào và trong 30 phút đến 2 giờ, có thể derive solution chính xác và implement được nó.*

*Cập nhật: June 2026 · Python 3.13 / PyPy 7.3.15 · CF / AtCoder / VNOI / LQDOJ / ICPC*

---

## 15. Lộ Trình Cụ Thể Cho Bài Toán VNOI & LQDOJ

### 15.1 Đặc Thù Của Hệ Thống Thi Việt Nam

**VNOI (Vietnam Online Judge — vnoi.info):**

VNOI là nền tảng lâu đời nhất của CP Việt Nam, chứa archive bài thi từ HSG tỉnh, HSG Quốc gia, VOI (Vietnam Olympiad in Informatics), và các kỳ thi đội tuyển qua nhiều năm. Đặc điểm kỹ thuật:

- Hệ thống chấm: custom judge với time limit thường 1–2 giây cho C++, nhân 3–5x cho Python/PyPy
- Nhiều bài cũ (pre-2010) không có subtask — phải AC hoàn toàn
- Bài HSG Quốc gia thường ở level CF 1800–2400
- Python support: có, nhưng TL multiplication factor phải check từng bài

**LQDOJ (lqdoj.edu.vn):**

Hệ thống của trường THPT Lê Quý Đôn, chuyên phục vụ học sinh chuẩn bị HSG. Đặc điểm:

- Bài được phân level rõ ràng (Dễ/Trung bình/Khó/Rất khó)
- Có nhiều contest theo từng chủ đề (Graph Contest, DP Contest, ...)
- Editorial tiếng Việt cho hầu hết bài
- Cộng đồng học sinh Việt Nam active
- Python/PyPy support tốt, TL thường đủ rộng

### 15.2 Lộ Trình VNOI/LQDOJ Song Song Với CF/AtCoder

Không phải "VNOI thay vì CF" — mà là "VNOI bổ sung cho CF". Chiến lược:

**Giai đoạn 1:** LQDOJ category "Dễ" trong mỗi topic song song với CF 800–1100. Lợi thế: editorial tiếng Việt dễ đọc, bài có context học sinh Việt Nam, community support.

**Giai đoạn 2:** LQDOJ category "Trung bình" + VNOI bài cổ điển (Sắp xếp, Graph cơ bản, DP cổ điển). Nhiều bài VNOI là "bài kinh điển Việt Nam" — biết chúng là credential khi nói chuyện với CP community Việt Nam.

**Giai đoạn 3:** VNOI bài HSG tỉnh (dễ hơn HSG QG), bài đội tuyển các tỉnh. Đây là level CF 1400–1800. LQDOJ "Khó" category.

**Giai đoạn 4:** VOI (Vietnam Olympiad in Informatics) bài năm gần đây. HSG Quốc gia bài. Đây là level CF 2000–2500. Có thể tham gia VOI trực tiếp nếu đủ điều kiện.

### 15.3 Những Bài VNOI/LQDOJ Quan Trọng Cần Làm

**Graph classics trên VNOI:**

- NKFLOW (max flow cổ điển)
- NKBM (bipartite matching)
- QBSCHOOL, NKGUARD (BFS/DFS applications)
- TFIELD (BFS on grid)

**DP classics:**

- COIN11 (Coin change variants)
- NKPALIN (Palindrome DP)
- TOURISM (DP on tree)
- LIS, DTTUI1 (LIS applications)

**Math/Number Theory:**

- PRIMES1 (Sieve application)
- NKPOW (Modular exponentiation)
- GCD (Extended GCD)

**Data Structures:**

- NKSGAME, NKLINEUP (Segment Tree)
- NKINV (BIT - inversions)
- KQUERY (BIT offline)

---

## 16. Kế Hoạch Dài Hạn & Milestone Tracking

### 16.1 Milestone Checklist Hoàn Chỉnh

Đánh dấu milestone khi đạt được — không phải khi "gần đạt". Tự honest với bản thân.

**Giai đoạn 0 — Hoàn thành khi:**

- [ ] Môi trường setup xong: CPython 3.13, PyPy3, VS Code, tasks.json
- [ ] Template fast I/O viết từ đầu < 90 giây
- [ ] Baseline đo xong: 20 bài CF 800–900 + 1 virtual Div.3
- [ ] Hiểu được tại sao PyPy nhanh hơn CPython cho Python loops
- [ ] Hiểu được tại sao C-backed functions không benefit từ PyPy

**Giai đoạn 1 — Hoàn thành khi:**

- [ ] CF rating: 900+
- [ ] Recall test pass (trong target time): I/O, list/dict/set ops, BFS, sieve, heapq
- [ ] Làm được CF Div.3 A–C trong 45 phút không tra cứu
- [ ] 100 bài CF đã làm tổng cộng
- [ ] Tỉ lệ AC lần đầu ≥ 55%
- [ ] Journal entries đầy đủ cho 50+ bài
- [ ] LQDOJ: clear toàn bộ "Dễ" category trong 3 topic

**Giai đoạn 2 — Hoàn thành khi:**

- [ ] CF rating: 1400+
- [ ] Recall test pass: iterative DFS (3 variants), Dijkstra, BIT, SegTree, DSU, BS on Answer
- [ ] Làm được CF Div.2 A–C trong 1 giờ, A–D trong 1h45
- [ ] 300 bài CF tổng cộng
- [ ] Tỉ lệ AC lần đầu ≥ 60%
- [ ] CSES: Introductory + Sorting + Graph + DP sections xong hết
- [ ] AtCoder: ABC A–D từ 10 contests gần nhất (ABC260+)

**Giai đoạn 3 — Hoàn thành khi:**

- [ ] CF rating: 1900+
- [ ] Recall test pass: KMP, Z-function, Rolling Hash, Tarjan SCC, LCA, HLD, Dinic's
- [ ] Làm được CF Div.1 A–B reliably, C thỉnh thoảng
- [ ] 600 bài CF tổng cộng
- [ ] Tỉ lệ AC lần đầu ≥ 65%
- [ ] CSES: toàn bộ 300 bài xong
- [ ] AtCoder ARC: A–B consistent
- [ ] VNOI: HSG tỉnh bài giải được

**Giai đoạn 4 — Ongoing milestones:**

- [ ] CF rating: 2100+ (Candidate Master)
- [ ] CF rating: 2400+ (Master)
- [ ] Suffix Array implement < 20 phút
- [ ] SAM implement < 30 phút
- [ ] HLD + SegTree implement < 20 phút
- [ ] VOI: giải được bài 1–2 (trong 5 bài)
- [ ] ICPC Regional Asia: tham gia và solve ≥ 3 bài

### 16.2 Khi Nào Xem Xét Chuyển Sang C++

Python là ngôn ngữ tốt để học CP. Nhưng ở một level nào đó, time limit sẽ trở thành wall không vượt được với Python. Những dấu hiệu cần xem xét chuyển:

**Dấu hiệu kỹ thuật:**

- TLE ngay cả với PyPy và fast I/O trên bài mà complexity đúng
- Bài yêu cầu NTT với N > 10⁵ (Python NTT quá chậm)
- Bài yêu cầu bitset optimization (Python không có native bitset)
- Contest chỉ cho CPython, không có PyPy
- ICPC: thường chỉ 1 compiler per team — team cần C++

**Dấu hiệu chiến lược:**

- Target là IOI/ICPC World Finals (yêu cầu C++ performance)
- CF rating đã đạt Expert (1900) và muốn lên Candidate Master (2100+) nhanh hơn
- Bài bạn muốn solve nhưng Python không qua được chiếm > 30% problem set

**Nhưng không có nghĩa abandon Python:**
Nhiều competitive programmers giỏi dùng cả hai — Python cho implementation speed, C++ cho TLE-sensitive bài. Kỹ năng Python bạn đã xây dựng không mất — algorithms, patterns, problem-solving framework đều transferable sang C++.

---

## 17. Tổng Kết — Principles Quan Trọng Nhất

### 17.1 Mười Điều Cần Nhớ Mỗi Ngày

**1. Fast I/O là bắt buộc, không phải optional.**
Mỗi solution phải dùng `sys.stdin.buffer.read()` hoặc `sys.stdin.readline`. Không có exception. Không có "chỉ bài nhỏ mới dùng input()". Hình thành thói quen từ bài đầu tiên.

**2. PyPy trước, CPython sau.**
Khi platform có PyPy: submit PyPy. Không cần lý do gì khác. Chỉ đổi sang CPython khi có lý do rõ ràng (library không available trên PyPy).

**3. C-backed functions > Python loops luôn luôn.**
`sum(arr)` > `for x in arr: total += x`. `sorted(arr)` > bất kỳ sort tự viết nào. `bisect.bisect_left()` > tự viết binary search. Không cần suy nghĩ — C-backed wins.

**4. Iterative DFS không phải recursive DFS.**
Trong Python CP, recursive DFS là anti-pattern. Không có "chỉ với bài nhỏ". Graph có thể là chain với N = 10⁵. Iterative DFS luôn đúng, recursive DFS có thể crash.

**5. Struggle trước, hint sau.**
15 phút tự mình struggle = 3 lần đọc editorial. Neural pathway được kích hoạt bởi retrieval failure, không phải bởi reading. Hard rule: 15 phút minimum trước hint đầu tiên.

**6. Journal every problem.**
Không phải "journal bài khó". Journal *mọi bài*. Entry có thể ngắn (5 phút) nhưng phải có: pattern, key insight, one mistake. Không có journal = không có compound learning.

**7. Recall test theo schedule.**
Algorithm học mà không recall test sau D+1, D+4, D+11, D+30 = wasted time. Memory decays fast. Schedule phải được follow, không phải "khi có hứng".

**8. Prove greedy trước khi implement.**
Greedy trông đúng ≠ greedy là đúng. Exchange argument hoặc "greedy stays ahead" phải được verify trước khi code. 5 phút prove > 30 phút debug WA do greedy sai.

**9. Contest simulation weekly.**
Virtual contest ít nhất 1 lần/tuần. Full simulation: timer, không internet khác, không gián đoạn. Luyện bài lẻ và luyện contest là hai kỹ năng khác nhau. Cả hai cần được train.

**10. Rating là lagging indicator, not leading.**
Rating tăng sau khi bạn đã giỏi hơn, không phải ngay khi bạn giỏi hơn. Đừng check rating hàng ngày. Check metric thực sự: tỉ lệ AC, thời gian per bài, recall test pass rate. Rating sẽ follow.

### 17.2 Câu Hỏi Tự Đánh Giá Cuối Mỗi Tháng

Hỏi bản thân 5 câu hỏi này vào cuối mỗi tháng. Honest answers — không self-deception:

1. **Progress check:** Rating tháng này thay đổi như thế nào? Tỉ lệ AC lần đầu thay đổi ra sao? Thời gian trung bình per bài có giảm không?

2. **Gap check:** Chủ đề nào mình consistently fail nhận ra? Bài nào WA vì lý do gì nhiều nhất (edge case? wrong approach? TLE? I/O?)

3. **Process check:** Có đang follow recall schedule không? Journal entries có đầy đủ không? Virtual contests có đủ không?

4. **Adjustment needed?** Có điều gì trong kế hoạch không work với mình cụ thể? Cần thêm thời gian ở chủ đề nào?

5. **Next month target:** Cụ thể, measurable, một câu: "Tháng tới tôi sẽ [X] được đo bằng [Y]."

---

*Lộ trình này không phải để đọc một lần. Nó là reference document — bookmark, chia section, và return về từng phần khi bạn cần. Version tốt nhất của document này là version bạn đã annotate, crossed out những gì không relevant, và added observations từ thực tế luyện tập của bạn.*

*Competitive programming là long game. Rating đi xuống sau một contest không phải failure — nó là data. Pattern không nhận ra được là opportunity, không phải weakness. Mỗi WA là một lesson được trả tiền bằng time thay vì money.*
'