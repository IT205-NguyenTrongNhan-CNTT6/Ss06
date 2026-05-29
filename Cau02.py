

error_items = 0 
i = 0
while True : 
    i += 1
    put = int(input(f"Nhập số lượng hàng lỗi của quầy {i} :"))
    if put == -1:
        print("Đã thống kê xong hàng lỗi ngày hôm nay")
        break
    else : 
        error_items += put 
print("Tổng số hàng lỗi hôm nay là :",error_items)  