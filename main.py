product_info = ("SP001", "Áo polo nam", "Size L", 299000)

new_pro_info = (product_info[0], product_info[1], product_info[2], 279000)

print(f"Mã sản phẩm: {new_pro_info[0]}")
print(f"Tên sản phẩm: {new_pro_info[1]}")
print(f"Số lượng thông tin sản phẩm: {new_pro_info[2]}")
print(f"Thông tin sản phẩm sau cập nhật: {new_pro_info[3]}")
print(f"Thông tin sản phẩm sau cập nhật: {new_pro_info}")

# Tuple product_info ban đầu có 4 phần tử, Phần tử "SP001" đang nằm ở index 0
# Dòng sau lấy sai mã sp vì lấy sai index
# Phần tử "Áo polo nam" đang nằm ở index 1. Dòng sau lấy sai mã sp vì lấy sai index
# product_length = product_info.length() sai vì không có phương thức length()
# Muốn đếm số phần tử trong tuple, cần dùng hàm len()
# product_info[3] = 279000 sai vì tuple không thể cập nhật lại giá trị
# Muốn cập nhật giá bán từ 299000 thành 279000, thì cần nhìn lên code của tôi
