# 1. PHÂN TÍCH INPUT / OUTPUT:
#    - Input:
#      + Dữ liệu hệ thống: Chuỗi văn bản thô 'raw_data' (Kiểu dữ liệu: String). 
#        * Mỗi nhân viên phân tách nhau bởi ký tự '|'.
#        * Các thông tin của một nhân viên phân tách nhau bởi ký tự ';'.
#        * Định dạng cấu trúc: [Mã ID];[Họ tên];[Số điện thoại];[Phòng ban]
#      + Dữ liệu nhập từ bảng điều khiển (Console Input):
#        * 'choice' (Kiểu dữ liệu: String): Lựa chọn menu điều hướng hệ thống ('1' đến '4').
#        * 'search_query' (Kiểu dữ liệu: String): Mã ID nhân viên cần tra cứu.
       
#    - Output:
#      + Chức năng 1: Xuất trực tiếp chuỗi thông tin thô 'raw_data' ra màn hình.
#      + Chức năng 2: In bảng báo cáo nhân sự đã làm sạch, căn lề cố định theo cột. 
#        * Số điện thoại được ẩn 6 số đầu (đổi thành '******') để bảo mật thông tin.
#        * Nếu số điện thoại chứa ký tự lạ (không phải số hoặc dấu gạch ngang), xuất 'Invalid Format'.
#      + Chức năng 3: In thông tin chi tiết của nhân viên có ID trùng khớp hoặc thông báo "Không tìm thấy nhân viên".
#      + Chức năng 4: In lời chào và kết thúc phiên làm việc của chương trình.

# 2. ĐỀ XUẤT GIẢI PHÁP VÀ KIỂM TRA HỢP LỆ (DATA VALIDATION):
#    - Sử dụng vòng lặp vô hạn 'while True' để giữ chương trình luôn chạy cho đến khi người dùng chủ động chọn '4' (break).
#    - Kiểm soát tính hợp lệ dữ liệu nhập của menu bằng cấu trúc rẽ nhánh 'if-elif-else'. Bắt toàn bộ các lựa chọn nằm ngoài khoảng 1-4.
#    - Giải pháp xử lý chuỗi động:
#      + Sử dụng kỹ thuật "Hai con trỏ chỉ mục" kết hợp phương thức '.find()' để xác định ranh giới của từng nhân viên ('|') và từng trường thông tin (';'). Cách này tối ưu bộ nhớ khi xử lý chuỗi lớn vì không phải tạo danh sách mảng phụ.
#      + Dùng '.strip()' để dọn sạch khoảng trắng dư thừa do người dùng nhập thô.
#      + Dùng '.upper()' để chuẩn hóa ID và Phòng ban thành chữ in hoa, '.title()' để viết hoa chữ cái đầu của Họ tên nhân viên.
#      + Dùng '.replace('-', '')' để làm sạch số điện thoại trước khi đưa vào hàm '.isdigit()' nhằm kiểm tra định dạng số hợp lệ.
#      + Dùng kỹ thuật cắt chuỗi Slicing '[6:]' kết hợp F-string để che giấu thông tin nhạy cảm của số điện thoại.
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-4): ").strip()
    
    if choice == '1':
        print("--- Dữ liệu gốc ---")
        print(raw_data)
        
    elif choice == '2':
        print("--- Báo cáo nhân sự ---")
        print(f"{'ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<10}")
        print("-" * 65)
     
        start_emp = 0
        while start_emp < len(raw_data):
            end_emp = raw_data.find('|', start_emp)
            if end_emp == -1:
                end_emp = len(raw_data)
     
            emp_str = raw_data[start_emp:end_emp]
          
            start_field = 0
           
            end_field = emp_str.find(';', start_field)
            if end_field != -1:
                emp_id = emp_str[start_field:end_field].strip().upper()
                start_field = end_field + 1
              
                end_field = emp_str.find(';', start_field)
                emp_name = emp_str[start_field:end_field].strip().title()
                start_field = end_field + 1
           
                end_field = emp_str.find(';', start_field)
                phone_raw = emp_str[start_field:end_field].strip()
                phone_clean = phone_raw.replace('-', '') 
                
                if phone_clean.isdigit():
                    phone = f"******{phone_clean[6:]}"
                else:
                    phone = "Invalid Format"
                start_field = end_field + 1
             
                department = emp_str[start_field:].strip().upper()
              
                print(f"{emp_id:<10} | {emp_name:<20} | {phone:<15} | {department:<10}")
          
            start_emp = end_emp + 1
            
    elif choice == '3':
        search_query = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        found = False
     
        start_emp = 0
        while start_emp < len(raw_data):
            end_emp = raw_data.find('|', start_emp)
            if end_emp == -1:
                end_emp = len(raw_data)
            
            emp_str = raw_data[start_emp:end_emp]
            start_field = 0
        
            end_field = emp_str.find(';', start_field)
            if end_field != -1:
                emp_id = emp_str[start_field:end_field].strip().upper()
  
                if emp_id == search_query:
                    start_field = end_field + 1
                   
                    end_field = emp_str.find(';', start_field)
                    emp_name = emp_str[start_field:end_field].strip().title()
                    start_field = end_field + 1
                 
                    end_field = emp_str.find(';', start_field)
                    phone_raw = emp_str[start_field:end_field].strip()
                    phone_clean = phone_raw.replace('-', '')
                    
                    if phone_clean.isdigit():
                        phone = f"******{phone_clean[6:]}"
                    else:
                        phone = "Invalid Format"
                    start_field = end_field + 1
                    
                    department = emp_str[start_field:].strip().upper()
                 
                    print("--- Thông tin nhân viên ---")
                    print(f"ID         : {emp_id}")
                    print(f"Họ tên     : {emp_name}")
                    print(f"Điện thoại : {phone}")
                    print(f"Phòng ban  : {department}")
                    
                    found = True
                    break
            
            start_emp = end_emp + 1
            
        if found == False:
            print("Không tìm thấy nhân viên")
            
    elif choice == '4':
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")