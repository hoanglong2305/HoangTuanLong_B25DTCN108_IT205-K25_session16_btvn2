# Lí do dòng lệnh new_prescription.append("Oresol") lại làm thay đổi cả biến yesterday_prescription nằm tít ở ngoài hàm:
# phép gán trên chỉ đang sao chép địa chỉ của đối tượng list trong bộ nhớ --> khi append() danh sách gốc bị thay đổi --> dữ liệu bị hỏng

# Để thực sự tạo ra một "bản sao" (copy) độc lập của List mà không ảnh hưởng đến List gốc, ta có thể dùng 1 số cách như sử dụng copy() hoặc là list()

# lí do lệnh new_prescription[0].replace("Panadol", "Paracetamol") không có tác dụng:
# Phương thức .replace() không hề chỉnh sửa chuỗi ban đầu, mà nó trả về một chuỗi mới đã được thay thế --> việc gọi hàm trên replace trên không gán ngược lại giá trị trả về --> chuỗi 'panadol' trong list không bị ảnh hưởng

# cách sửa lại câu 3 để phần tử ở vị trí index 0 của danh sách thực sự được cập nhật thành tên thuốc mới: gán giá trị mới vào hàm replace() trả về ngược lại vào vị trí đó
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

def update_prescription(old_prescription):

    new_prescription = list(old_prescription)

    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    new_prescription.append("Oresol")
    
    return new_prescription

today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)