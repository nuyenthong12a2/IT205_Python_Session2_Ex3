print("--- HỆ THỐNG KHỞI TẠO & PHÂN LUỒNG BỆNH ÁN SỐ ---")


ho_ten_raw = input("Nhập họ và tên bệnh nhân: ")
tuoi_raw = input("Nhập tuổi bệnh nhân: ")


ho_ten = ho_ten_raw.strip()
tuoi = int(tuoi_raw)

print("-" * 40) 



if ho_ten == "" or tuoi < 0 or tuoi > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    print("Chương trình đã dừng. Vui lòng chạy lại và nhập đúng dữ liệu.")

else:

    if tuoi < 6:
        phan_luong = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif tuoi >= 80:
        phan_luong = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        phan_luong = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
        
    
    print("=== PHIẾU KHÁM BỆNH ĐIỆN TỬ ===")
    print("Bệnh nhân :", ho_ten)
    print("Tuổi      :", tuoi, "tuổi")
    print("Phân luồng:", phan_luong)
    print("===============================")