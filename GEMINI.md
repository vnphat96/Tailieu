# Quy ước soạn LaTeX VNPmath (`D:\Tailieu`)

Khi tạo, chỉnh sửa hoặc biên dịch bất kỳ file `.tex` nào trong dự án này, luôn kích hoạt skill `vnpmath-latex` (và tra cứu `CheatSheet-LaTeX-VNPmath.md` khi cần chi tiết lệnh).

## Quy tắc bắt buộc
- **Trình biên dịch:** Chỉ dùng **pdfLaTeX** (`latexmk -pdf -synctex=1 -interaction=nonstopmode <main>.tex`). Không dùng XeLaTeX hay LuaLaTeX.
- **Thư mục `ans/`:** Do LaTeX tự sinh qua `\Opensolutionfile` / `\Closesolutionfile` — tuyệt đối không sửa tay.
- **Bảng đáp án trong tài liệu học tập:** Trong bài giảng/tài liệu học tập không cần xuất bảng đáp án — chuyển `\indapan` sang comment `%\indapan{...}{...}` và không bắt lỗi đồng bộ số cột `\indapan`.
- **Cú pháp `ex_test.sty` v3.3.4:** Tuỳ chọn danh sách câu đặt **trước** tên môi trường (`\showansEX[1,3]{vd}`, `\hideansEX[3,7]{ex}`), không dùng cú pháp cũ v3.1.
- **Thứ tự preamble:** `\def\kieumau` và `\def\leftnote` phải đặt trước `\input{cautrucDT/Khai-bao-cho-file-mainDT}`.
- **Quy ước toán học & văn bản:**
  - Dùng `\dfrac` cho phân số trong câu, `\heva{}` / `\hoac{}` thay cho `cases`, `\mathscr{D}` cho tập xác định.
  - Dấu phẩy thập phân viết `{,}` (ví dụ `2{,}4` trong công thức); ngoặc kép dùng `\lq\lq ... \rq\rq`.
  - **Số có nhiều hơn 3 chữ số:** Dấu cách hàng nghìn (`\,`, ví dụ `3\,200`) được thêm **thủ công tùy ngữ cảnh** — không tự ý bắt lỗi hoặc ép thêm `\,` cho mọi số 4+ chữ số.
  - **Tên gọi phi toán học:** Không bọc `$...$` cho các tên gọi thông thường (ví dụ `lớp 12A`, `lớp 10A`, `công việc A`, `thành phố A, B, C` — không viết `$12A$` hay `$10$A`).
  - **Công thức hiển thị (`$$...$$`):** Cho phép dùng `$$...$$`; đặt dấu `.` hoặc `,` kết thúc câu/vế **bên trong** công thức hiển thị (ví dụ `$$x=2.$$`, `$$x=2,$$`) để dấu câu không bị rơi xuống dòng dưới.
  - Mỗi `\choice` có đúng 1 `\True` và không có dòng trống giữa các phương án; `\shortans` chỉ gồm tối đa 4 ký tự thuộc `[0-9]`, dấu phẩy `,` và dấu trừ `-` (ví dụ `\shortans{-1,23}` — không dùng `$...$`, `{,}`, dấu cách hay `\,`).
  - Giữ đủ 3 nhóm comment `%[Nguồn]%[Người soạn]%[Mã ID]` trên cùng dòng `\begin{ex}`.
- **Chế độ trang:** Chỉ đặt `\NOTE` / `\FULLWIDTH` ở đầu phần/đầu trang; không gọi `\notename` sau `\FULLWIDTH`.
