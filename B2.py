# 1. Phân tích lỗi
# Biến total_points khai báo ở dòng 2 là Global hay Local? Tại sao?
# Đây là biến toàn cục (Global). Lý do là vì biến này được khai báo ở cấp độ cao nhất của file script, nằm hoàn toàn bên ngoài các hàm,
# nên theo lý thuyết, mọi nơi trong chương trình đều có thể nhìn thấy nó.
# Giải thích lỗi UnboundLocalError và lý do Python coi total_points là biến cục bộ:
# Trong Python, khi bạn thực hiện một phép gán (sử dụng dấu =) cho một biến ở bên trong hàm, Python sẽ mặc định coi biến đó là một biến cục
# bộ mới của hàm đó.
# Ở câu lệnh total_points = total_points + points_earned, Python thấy bạn đang gán giá trị cho total_points nên nó coi đây là biến cục bộ.
# Tuy nhiên, ở vế phải của dấu bằng, bạn lại đang cố gắng cộng giá trị của chính nó (total_points) với points_earned trước khi biến cục bộ này được khởi tạo giá trị. Do đó, 
# Python báo lỗi UnboundLocalError (tham chiếu đến một biến cục bộ trước khi nó được gán giá trị).
# Nếu chỉ đọc (print) biến total_points thay vì thay đổi (gán) thì có lỗi không?
# Không bị lỗi. Nếu bạn chỉ dùng lệnh print(total_points) bên trong hàm mà không có bất kỳ dòng nào gán lại giá trị cho nó,
# Python sẽ tự động tìm kiếm biến total_points ở phạm vi toàn cục để lấy giá trị ra in.
# Cách sửa 1 (Dùng từ khóa):
# Để nói với Python rằng "Hãy sử dụng biến toàn cục ở bên ngoài", ta dùng từ khóa global.
# Cú pháp viết lại bên trong hàm sẽ là:
# global total_points
# total_points = total_points + points_earned
# Cách sửa 2 
# Một "pure function" (hàm thuần khiết) không nên phụ thuộc hoặc làm thay đổi trực tiếp biến toàn cục bên ngoài.
# Nó nên nhận các dữ liệu cần thiết qua tham số (parameters) và dùng lệnh return để trả về kết quả mới.
# 2. Sửa lỗi 
# Dưới đây là mã nguồn đã được tối ưu, tuân thủ nguyên tắc sử dụng tham số đầu vào và trả kết quả thay vì can thiệp biến toàn cục.
total_points = 100
def add_reward_points(current_points, points_earned):
    print(f"Da cong them {points_earned} diem.")
    return current_points + points_earned
total_points = add_reward_points(total_points, 50)
print(f"Tổng điểm của 2 khách hàng {total_points}")