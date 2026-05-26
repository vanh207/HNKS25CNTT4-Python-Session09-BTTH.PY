"""
    HỆ THỐNG QUẢN LÝ DOANH THU CỬA HÀNG CAFE
    INPUT: 
        TÊN CHI NHÁNH: 
        DOANH THU
        TRẠNG THÁI
    OUT:
        + Hiển thi báo cáo doanh thu toognr hợp
        + Thống kê chi nhánh cố doanh thu cao nhất và thấp nhất
        + Lọc doanh sách cơ sở không đạt chỉ tiêu
        
""" 

branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]
LINE = "+" + "-"*57 + "+"
while True:
    try:
        choose = int(input(
            f"{LINE} \n"
            f"+{"HỆ THÔNG QUẢN LÝ DOANH THU HIGHLANDS".center(57, "=")}+\n"
            f"| {"1. Hiển thị báo cáo doanh thu tổng hợp ".ljust(56, " ")}|\n"
            f"| {"2. Thống kê chi nhánh cao nhất/ thấp nhất ".ljust(56, " ")}|\n"
            f"| {"3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)".ljust(56, " ")}|\n"
            f"| {"4. Thoát chương trình ".ljust(56, " ")}|\n"
            f"{LINE} \n"
            f"> Lựa chọn của bạn: "        
        ))
    except:
        print("[LỖI] lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 - 4")
        continue
    match choose:
        case 1:
            print()
            print(f"{"BÁO CÁO DOANH THU TỔNG HỢP".center(65, "-")}")
            print(f"{"Tên cơ sở":<30} | {"Doanh thu":<20} | {"Trạng thái":<10} ")
            print("-"*65)
            for index, value in enumerate(branch_names):
                print(f"{value:<30} | {daily_revenues[index]:<20} | {"Đạt" if target_achieved[index] else "Không Đạt"}")
            print("-"*65)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")
            print()            
        case 2:
            print()
            print("--- THỐNG KÊ CỞ SỞ NỔI BẬT ---")
            print(
                f"Tên chi nhánh có doanh thu cao nhất là: {branch_names[daily_revenues.index(max(daily_revenues))]} với doanh thu là {f"{max(daily_revenues):,}".replace(",", ".")} VND \n"
                f"Tên chi nhánh có doanh thu thấp nhất là: {branch_names[daily_revenues.index(min(daily_revenues))]} với doanh thu là {f"{min(daily_revenues):,}".replace(",", ".")} VND \n")
            print()
        case 3:
            need_support = []
            print()      
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ ĐƯỢC TRA CỨU ---")
            for index, value in enumerate(target_achieved):
                if(not value):
                    need_support.append(branch_names[index])
                    
            print(need_support)
            print()
        case 4:
            
            print("Hệ thống ghi nhận dữ liệu hoàn tất, Tạm biệt")
            break
        case _:
            print("Nhập sai chức nặng !")
            