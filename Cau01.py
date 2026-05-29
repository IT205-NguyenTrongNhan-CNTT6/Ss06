
store = int(input("Nhập vào số lượng tồn kho:"))

if store >= 50:
    print("Tình trạng: Hàng đầy kho")
elif 10 <= store < 50:
    print("Tình trạng:Mức an toàn")
else: 
    print("Tình trạng:Sắp hết hàng cần báo cáo nhập thêm")