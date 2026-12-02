---
name: publish-lg-drive
description: >-
  Copy file PDF lời giải (ví dụ 10CD.pdf, 11.pdf, 12.pdf) thành <MA>-LG.pdf theo
  mã QR trong file .tex chính, tự động cập nhật hoặc tải lên thư mục Google
  Drive "Dap an BT TN", và tự động sinh ảnh QRcode/<MA>.png + biên dịch lại bằng
  pdfLaTeX cho các file mới chưa có mã QR. Kích hoạt khi người dùng yêu cầu đổi
  tên, tạo mã QR, xuất bản, cập nhật hoặc gửi file PDF lời giải lên Google Drive
  trong dự án D:\Tailieu.
---

# Xuất bản PDF lời giải & tự động tạo mã QR (`Dap an BT TN`)

Quy trình chuẩn cho dự án `D:\Tailieu` để tạo bản PDF lời giải `<MA>-LG.pdf` (giữ nguyên `<main>.pdf` gốc), đồng bộ lên Google Drive (giữ nguyên link QR nếu file đã tồn tại), và tự động sinh ảnh `QRcode/<MA>.png` + nhúng lại vào PDF nếu là file mới.

## Cấu hình đích

- **Thư mục Google Drive:** `Dap an BT TN`
- **Folder ID:** `1BdbtkBCRAWFyiTV-DZFcy_0v1WMqSmYO`
- **URL:** `https://drive.google.com/drive/folders/1BdbtkBCRAWFyiTV-DZFcy_0v1WMqSmYO`
- **Thư mục ảnh QR cục bộ:** `d:\Tailieu\QRcode\<MA>.png` (`250×250` PNG đen-trắng)
- **Quy ước đặt tên PDF lời giải:** `<MA>-LG.pdf`

## Các bước thực hiện

### Bước 1: Xác định file nguồn và mã `<MA>`
1. Xác định file `.tex` chính (file đang mở hoặc người dùng chỉ định, ví dụ `10CD.tex`, `11.tex`, `12.tex`, `9.tex`) và file `.pdf` tương ứng (`<main>.pdf`).
2. Nếu người dùng đã nêu rõ `<MA>` mới (ví dụ `10H5`), dùng trực tiếp `<MA>` đó.
3. Nếu người dùng chưa nêu `<MA>`, đọc file `.tex` chính (bỏ qua dòng comment `%`):
   - **Ưu tiên 1 (Chuyên đề):** Tìm `\includegraphics[...]{QRcode/<MA>.png}` không bị comment.
   - **Ưu tiên 2 (Đề thi):** Nếu không có ảnh `QRcode/` đang bật, tìm `\def\QRde{<MA>}` không bị comment.
   - Nếu không tìm thấy hoặc tìm thấy nhiều hơn 1 mã đang bật, dừng lại và hỏi người dùng xác nhận `<MA>`.

### Bước 2: Kiểm tra file PDF lời giải
1. Kiểm tra `d:\Tailieu\<main>.pdf` tồn tại và mới hơn `<main>.tex`.
2. Kiểm tra trong `<main>.tex` có `\hienLG` không bị comment (đảm bảo PDF đang bật phần lời giải).
3. Nếu `<main>.pdf` chưa có, cũ hơn `.tex`, hoặc `\hienLG` đang bị ẩn → báo rõ cho người dùng biết trước khi tiếp tục (hoặc biên dịch bằng `latexmk -pdf -synctex=1 -interaction=nonstopmode <main>.tex` nếu người dùng đồng ý).

### Bước 3: Kiểm tra trạng thái trên Drive và ảnh QR cục bộ
Sử dụng CLI `gdrive` (xem skill `gdrive` nếu cần khởi tạo hoặc đăng nhập lại).

1. Tìm `<MA>-LG.pdf` trong thư mục đích:
   ```powershell
   gdrive readonly search --parent-id 1BdbtkBCRAWFyiTV-DZFcy_0v1WMqSmYO --name-exact "<MA>-LG.pdf"
   ```
2. Kiểm tra `d:\Tailieu\QRcode\<MA>.png` có tồn tại chưa.

### Bước 4A: File ĐÃ TỒN TẠI trên Drive (`<FILE_ID>`)
1. Copy `d:\Tailieu\<main>.pdf` thành `d:\Tailieu\<MA>-LG.pdf` (giữ nguyên `<main>.pdf`, ghi đè `<MA>-LG.pdf` nếu đã có):
   ```powershell
   Copy-Item -Path "d:\Tailieu\<main>.pdf" -Destination "d:\Tailieu\<MA>-LG.pdf" -Force
   ```
2. Cập nhật đè tại chỗ để **giữ nguyên File ID, quyền chia sẻ và link mã QR**:
   ```powershell
   gdrive mutate update <FILE_ID> "d:\Tailieu\<MA>-LG.pdf"
   ```
3. Nếu vì lý do nào đó `d:\Tailieu\QRcode\<MA>.png` chưa có trên máy, chạy script tạo QR ở Bước 4B (dùng link `https://drive.google.com/file/d/<FILE_ID>/view`) và hỏi người dùng có cần biên dịch lại để nhúng QR không.

### Bước 4B: File MỚI (chưa có trên Drive — Cách 1 khép kín)
1. Copy `d:\Tailieu\<main>.pdf` thành `d:\Tailieu\<MA>-LG.pdf` (giữ nguyên `<main>.pdf`):
   ```powershell
   Copy-Item -Path "d:\Tailieu\<main>.pdf" -Destination "d:\Tailieu\<MA>-LG.pdf" -Force
   ```
2. Tải lên thư mục `Dap an BT TN` để tạo `<FILE_ID>` cố định:
   ```powershell
   gdrive mutate upload "d:\Tailieu\<MA>-LG.pdf" --parent 1BdbtkBCRAWFyiTV-DZFcy_0v1WMqSmYO
   ```
3. Kiểm tra quyền chia sẻ bằng `gdrive readonly permissions <FILE_ID>` để xác nhận đã kế thừa `anyoneWithLink` (reader) từ thư mục cha.
4. Sinh ảnh QR `250×250` lưu vào `d:\Tailieu\QRcode\<MA>.png`:
   ```powershell
   python "d:\Tailieu\.agents\skills\publish-lg-drive\scripts\make_qr.py" "https://drive.google.com/file/d/<FILE_ID>/view" "d:\Tailieu\QRcode\<MA>.png"
   ```
5. Cập nhật tham chiếu QR trong `<main>.tex`:
   - Nếu đang dùng chế độ chuyên đề (`\includegraphics[...]{QRcode/...}` đang bật): cập nhật thành `QRcode/<MA>.png`.
   - Nếu đang dùng chế độ đề thi (`\def\QRde{...}` đang bật): cập nhật thành `\def\QRde{<MA>}`.
6. Biên dịch lại `<main>.tex` bằng **pdfLaTeX** (theo quy ước `GEMINI.md`):
   ```powershell
   latexmk -pdf -synctex=1 -interaction=nonstopmode <main>.tex
   ```
7. Copy bản `<main>.pdf` mới biên dịch (đã có mã QR) thành `d:\Tailieu\<MA>-LG.pdf` (giữ nguyên `<main>.pdf`):
   ```powershell
   Copy-Item -Path "d:\Tailieu\<main>.pdf" -Destination "d:\Tailieu\<MA>-LG.pdf" -Force
   ```
8. Cập nhật đè bản PDF hoàn chỉnh lên đúng `<FILE_ID>` vừa tạo (giữ nguyên link QR):
   ```powershell
   gdrive mutate update <FILE_ID> "d:\Tailieu\<MA>-LG.pdf"
   ```

### Bước 5: Xác minh & báo cáo
- Chạy `gdrive readonly info <FILE_ID>` để xác nhận tên file, kích thước, thời gian `Modified`.
- Trả về cho người dùng: đường dẫn file cục bộ, đường dẫn ảnh QR (nếu mới tạo), và link Google Drive `https://drive.google.com/file/d/<FILE_ID>/view`.
