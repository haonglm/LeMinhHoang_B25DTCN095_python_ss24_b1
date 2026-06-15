# gán trực tiếp order_table1.total_amount = 0 vi phạm tính chất đóng gói bởi vì nó yêu cầu che giấu trạng thái bên trong và chỉ cho thay đổi dữ liệu qua các phương thức công khai. Việc để thuộc tính cho phép bên ngoài can thiệp tự do vào dữ liệu nhạy cảm là sai quy chuẩn thiết kế.
# thêm 2 dấu gạch dưới từ total_amount thành __total_amount. Python sẽ tự động đổi tên biến trong bộ nhớ để chặn đứng việc truy cập hoặc ghi đè trực tiếp từ bên ngoài.
# sử dụng Decorator @property để tạo ra một Getter phương thức. Thằng này giúp bên ngoài vẫn gọi xem được tổng tiền như một thuộc tính thông thường, nhưng nếu cố tình dùng phép gán = để sửa giá trị thì Python sẽ ném lỗi chặn lại ngay
# Python không hề sửa biến Class chung của hệ thống. Thay vào đó, nó đang tự tạo ra một biến Instance mới cũng tên là vat_rate nằm riêng lẻ bên trong vùng nhớ của order_table1. Điều này làm mờ biến Class gốc, dẫn đến việc chỉ có order_table1 bị đổi thuế, còn các bàn khác (order_table2) không hề bị ảnh hưởng
# Ta phải chuyển đổi hàm thành một Class Method bằng cách đặt Decorator @classmethod ngay phía trên hàm. Đồng thời, thay thế tham số self (đại diện cho đối tượng) bằng tham số cls (đại diện cho chính Class đó) để thao tác trực tiếp lên biến toàn cục của lớp.

# Hệ thống quản lý hóa đơn Rikkei Coffee
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute)
    vat_rate = 0.10  # Mặc định ban đầu là 10%

    def __init__(self, table_number):
        self.table_number = table_number
        # Bảo vệ thuộc tính tổng tiền bằng ký tự đặc biệt __
        self.__total_amount = 0  

    # Thao tác đọc tổng tiền an toàn (Chỉ đọc, chặn gán đè)
    @property
    def total_amount(self):
        return self.__total_amount

    # Phương thức thêm tiền món ăn vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tổng tiền khách phải trả 
    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder.vat_rate)

    # Viết lại phương thức cập nhật thuế thành một Class Method để đồng bộ hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

# Mở hóa đơn cho 2 bàn riêng biệt
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món bình thường
order_table1.add_item(50000)  # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000)  # Bàn 2 gọi Trà đào

try:
    order_table1.total_amount = 0
except AttributeError:
    print("[HỆ THỐNG]: Phát hiện hành vi can thiệp trái phép vào tổng tiền! Đã chặn đứng thành công.")

# cập nhật thuế VAT xuống 8% thông qua Class Method
CoffeeOrder.update_vat_rate(0.08)

# In
print("====== KẾT QUẢ ĐIỀU TRA HOÁ ĐƠN RIKKEI COFFEE ======")
print(f"Tổng tiền thực tế của Bàn 1 (Chưa VAT): {order_table1.total_amount} VNĐ (Tấn công thất bại!)")
print(f"Tổng hóa đơn Bàn 1 (Sau 8% VAT): {order_table1.calculate_final_bill()} VNĐ")
print("-" * 52)
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate * 100}%")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate * 100}% (Đã đồng bộ thành công!)")
print("====================================================")