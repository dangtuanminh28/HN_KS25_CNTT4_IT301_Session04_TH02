# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | parse_money(int), parse_rate(str) | In ra: "Đã lưu: gửi <tiền>, lãi <năm>%/năm."| Bẫy 4: nhập sai "Lỗi: tiền phải là số nguyên"|
| 2 | số tháng(int)| In ra: "Sau <n> tháng: <tiền>" | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

## 2. Luồng chương trình
```
1. Khởi tạo saved = rỗng (chưa có tiền gửi, lãi suất).
2. Lặp vô hạn:
   - In menu và đọc choice = input().strip().
   - Nếu choice == "1": nhập tiền gửi, lãi suất -> parse; hợp lệ thì lưu vào saved, sai thì in "Lỗi: ...".
   - Nếu choice thuộc {"2", "3", "4"}:
       + Nếu saved rỗng: in "Chưa nhập tiền gửi và lãi suất (chức năng 1)."
       + Nếu đã có saved: nhập & kiểm tra tham số -> gọi hàm đệ quy -> in kết quả (hoặc "Lỗi: ..." nếu có ValueError).
   - Nếu choice == "5": in lời chào và thoát vòng lặp.
   - Các trường hợp khác: in "Lỗi: ...".
```
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | months <= 0: trả về principal | Tính interest = principal * rate_bp // 120000, gọi balance_after(principal + interest, rate_bp, months - 1) | Months giảm 1 mỗi bước và bị chặn <= 0, nên luôn months <= 0 sau tối đa 600 bước |
| months_to_reach | principal >= target: trả về months <br> interest <= 0: trả về lỗi ValueError <br> months >= MAX_MONTHS: trả về lỗi ValueError| Gọi months_to_reach(principal + interest, rate_bp, target, months + 1) | Khi interest <= 0, hàm báo lỗi ngay thay vì lặp vô hạn nếu số dư tăng chậm, months tăng 1 mỗi bước và điều kiện dừng khi MAX_MONTHS = 60 |
| yearly_table | years <= 0: trả về rỗng [] | Số dư sau 12 tháng (balance_after) đứng đầu list, nối với yearly_table(số_dư_đó, rate_bp, years - 1) | Years giảm 1 mỗi lần gọi |

## 4. Độ sâu đệ quy và giới hạn 600 tháng
- Số tầng gọi tối đa của months_to_reach: Tối đa 601 tầng gọi (từ months = 0 đến months = 600, cộng thêm 1 khung gọi ban đầu từ nơi gọi).
- Vì giới hạn độ sâu đệ quy mặc định của Python thường là 1000 khung ngăn xếp. Việc đặt MAX_MONTHS = 600 giữ số tầng gọi của months_to_reach và balance_after luôn nằm dưới 1.000, nên không thể đạt trong khung thời gian tích lũy hợp lý