# 1.1. Phân tích Input / Output
# Input:
# raw_batch (str): Chuỗi mã kho hàng dạng LOAI-QUOCGIA-NAM-SERIAL, cách nhau bằng dấu ; 
# (chứa khoảng trắng, viết hoa/thường lẫn lộn).
# option (int): Lựa chọn menu (1-4).
# serial_input (str): 2 chữ số cuối của Serial cần tìm.
# Output: Báo cáo kiểm kê đã chuẩn hóa (in hoa, năm 4 chữ số), trạng thái kiểm định 
# (Pass / Reject) và kết quả lọc theo yêu cầu.
# 1.2. Giải pháp & Xử lý Edge Cases
# Menu hệ thống: Bọc int(input()) trong try...except để chống crash khi nhập chữ.
# Làm sạch dữ liệu: Dùng .split(";"), .strip() và .upper() để tách chuỗi, xóa khoảng
# trắng và viết hoa toàn bộ.
# Xử lý lỗi mã vạch (Edge Case): * Kiểm tra nếu mã sau khi .split("-") không đủ 4 
# phần thì báo lỗi cấu trúc (Reject), tránh lỗi IndexError.
# Dùng .isdigit() kiểm tra Serial xem có phải là số không.
# Thuật toán tra cứu: Dùng slice serial[-2:] lấy 2 số cuối và so sánh bằng toán tử == với serial_input.

option = 0

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 " 
new_raw_batch = raw_batch.split(";")
print(new_raw_batch)

while option != 4:
    option = int(input
    ("""
    ===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
    1. Hiển thị chuỗi mã vạch gốc
    2. Giải mã, làm sạch và in báo cáo kiểm kê
    3. Tra cứu nhanh theo đuôi Serial
    4. Thoát chương trình
    Nhập lựa chọn của bạn (1-4): """))
    
    match option:
        case 1:
            print('Chuỗi và mã vạch gốc: ')
            print(raw_batch)
        case 2:
            length = len(new_raw_batch)
            count = 0
            count_is_valid = 0
            for i in range(length):
                list_raw = new_raw_batch[i].strip().upper()

                item_list_raw = list_raw.split("-")
                id_pro = item_list_raw[0]
                national = item_list_raw[1]
                year_2_num = item_list_raw[2]
                serial = item_list_raw[3]

                year_4_num = "20" + year_2_num

                if serial.isdigit():
                    status = "Pass"
                    count_is_valid += 1
                else:
                    status = "Lỗi Serial - Reject"

                print(f"MÃ SP: {id_pro} | XUẤT XỨ: {national} | NĂM SX: {year_4_num} | SERIAL: {serial} | TRẠNG THÁI: {status}\n")
                count += 1
            print(f'Đã giải mã thành công {count_is_valid} sản phẩm hợp lệ / Tổng số {count} sản phẩm.')
        case 3:
            serial_input = input('Nhập vào 2 số cuối của serial cần tìm: ').strip()
            length = len(new_raw_batch)
            for i in range(length):
                list_raw = new_raw_batch[i].strip().upper()

                item_list_raw = list_raw.split("-")
                serial = item_list_raw[3]
            if serial_input.find(serial[1::1]):
                print(f'Tìm thấy sản phẩm có đuôi serial là {serial_input}')
            else:
                print(f'Không có sản phẩm nào có đuôi serial là {serial_input}')
        case 4:
            print('Đóng ca kiểm kho. Chào tạo biệt!')
        case _:
            print('Chức năng không tồn tại, vui lòng nhập số từ 1-4!')
            