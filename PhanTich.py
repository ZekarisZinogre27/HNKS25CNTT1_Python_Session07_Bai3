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