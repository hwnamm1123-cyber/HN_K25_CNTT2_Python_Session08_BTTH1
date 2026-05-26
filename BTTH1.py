# Khởi tạo
user_name = ''
video_title = ''
video_desc = ''
video_hashtags = ''

while True:
    print("===== HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")

    choice = input('Nhập vào lựa chọn của bạn (1-5): ').strip()

    match choice:
        case '1':
            print('Nhập nội dung video mới')
            raw_user = input("Nhập tên tài khoản: ")
            raw_title = input("Nhập tiêu đề video: ")
            raw_desc = input("Nhập mô tả video: ")
            raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

            # check tk rỗng
            if raw_user.strip() == '':
                print('Lỗi tên tk không được để trống!')
                continue

            if raw_desc.strip() == '':
                print('Lỗi mô tả tk không được để trống!')
                continue

            # dl hơpk hệ sẽ gán và chuẩn hóa
            user_name = raw_user.strip()
            video_title = raw_title.strip().title()
            video_desc = raw_desc.strip()

            # Xóa hheet khoảng trắng và xử lí phẩy bằng strip nếu gõ thừa
            video_hashtags = raw_hashtags.replace(" ", "").strip(",")

            desc_length = len(video_desc)

            # tính has bằng cách đếm dấu phẩy
            if video_hashtags == "":
                hashtags_count = 0
            else:
                hashtags_count = video_hashtags.count(",") + 1

            # print
            print(" BÁO CÁO THỐNG KÊ VIDEO ")
            print(f"Tên tài khoản: {user_name}")
            print(f"Tiêu đề chuẩn hóa: {video_title}")
            print(f"Mô tả video: {video_desc}")
            print(f"Độ dài mô tả: {desc_length} ký tự")
            print(f"Chuỗi hashtag hệ thống: {video_hashtags}")
            print(f"Số lượng hashtag: {hashtags_count}")

        case '2':
            if user_name == "":
                print("Chưa có dữ liệu video")
                continue
                
            print("CHUẨN HÓA TÊN TÀI KHOẢN ")
            print(f"Tên tài khoản ban đầu: {user_name}")
            
            chuan_hoa_user = user_name.lower()
            # check bắt đầu @
            if not chuan_hoa_user.startswith("@"):
                chuan_hoa_user = "@" + chuan_hoa_user
                
            print(f"Tên tài khoản sau chuẩn hoá: {chuan_hoa_user}")

        case '3':
            print("KIỂM TRA HASHTAG MỚI")
            check_hst = input("Nhập hashtag mún kiểm tra: ").strip().replace(" ", "")
            
            is_valid = True
            
            if check_hst == "":
                print("Hashtag không được rỗng!")
                is_valid = False
            elif not check_hst.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")
                is_valid = False
            elif len(check_hst) < 2:
                print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
                is_valid = False
            
            # tiến hành nối chuỗi
            if is_valid:
                print("Hashtag hợp lệ")
                if video_hashtags == "":
                    video_hashtags = check_hst
                else:
                    video_hashtags = f"{video_hashtags},{check_hst}"
                print(f"Đã nối thêm vào chuỗi hashtag hiện tại: {video_hashtags}")

        case "4":
            if video_desc == "":
                print("Chưa có mô tả video!")
                continue
                
            print("TÌM KIẾM & THAY THẾ TỪ KHÓA")
            find_key = input("Nhập từ khóa cần tìm: ")
            replace_key = input("Nhập từ khóa thay thế: ")
            
            if find_key in video_desc:
                video_desc = video_desc.replace(find_key, replace_key)
                
                print("Xử lý thành công!")
            else:
                print(f"Không tìm thấy từ khóa '{find_key}' trong đoạn mô tả hiện tại!")

        case "5":
            print("Thoát chương trình")
            break

        # xử lý bẫy 4
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1-5!")