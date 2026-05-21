# (1) Phân tích và thiết kế giải pháp (Bắt buộc)

# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
#     Input: number_room - int
#            number_row - int
#            number_chair - int

#     Output: Nếu dữ liệu không hợp lệ => in ra thông báo lỗi
#             Nếu dữ liệu hợp lệ => in ra vị trí ghế

# Đề xuất giải pháp: Cách sử dụng vòng lặp, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
#     Nhập số lượng phòng: Nếu <= 0 thì thông báo lỗi
#                          Còn lại thì duyệt từng phòng => vòng lặp for

#     Nhập số lượng hàng và ghế: Nếu <= 0 hoặc >= 10 thì thông báo lỗi
#                                Còn lại thì in ra sơ đồ ghế


# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý các Edge cases đã nêu ở trên.
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.

number_room = int(input('Nhập số lượng phòng: '))
if number_room <= 0:
    print('Số lượng phòng học không hợp lệ')
else:
    for room in range(1, number_room + 1):
        print(f'Phòng {room}')
        number_row = int(input('Nhập số hàng ghế: '))
        number_chair = int(input('Nhập số lượng ghế trên từng hàng: '))

        if number_row <= 0 or number_chair <= 0:
            print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này')
            break
        elif number_row >= 10 or number_chair >= 10:
            print('Phòng quá lớn. Dừng nhập dữ liệu')
            continue
        else:
            for row in range(1, number_row + 1):
                for chair in range(1, number_chair + 1):
                    print('*', end = '')
                print()