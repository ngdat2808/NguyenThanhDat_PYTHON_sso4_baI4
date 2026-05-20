ma_so_bi_an = 79
win = False

for i in range(1, 6):
    doan_so = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    
    if doan_so == ma_so_bi_an:
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        win = True
        break
    elif doan_so < ma_so_bi_an:
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")

print("--- TRÒ CHƠI KẾT THÚC ---")
if win:
    print("Phần quà đặc biệt từ Rikkei Store đã thuộc về bạn!")
else:
    print(f"Bạn đã hết lượt đoán. Mã số bí ẩn là {ma_so_bi_an}. Chúc bạn may mắn lần sau!")