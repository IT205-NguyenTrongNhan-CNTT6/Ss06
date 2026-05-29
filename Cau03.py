
ton_kho = 100 
while ton_kho <= 100 : 
    delivery = int(input("Nhập vào số lượng hàng muốn xuất : "))
    if delivery < 0 : 
        print("Không được nhập số âm,vui lòng nhập lại")
    elif delivery > 100 :
        print("Kho hàng không đủ, vui lòng nhập lại")
    else : 
        value = ton_kho - delivery 
        print(f"Xuất kho thành công : {delivery} hàng")
        print(f"Tồn kho còn : {value} hàng")
        break
