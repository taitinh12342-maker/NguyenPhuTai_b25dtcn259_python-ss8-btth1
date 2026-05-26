username = ""
video_title = ""
video_description = ""
hashtag_list = []


while True:
    print("\n+===========================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK     |")
    print("+===========================================+")
    print("| 1. Nhập và phân tích thông tin video      |")
    print("| 2. Chuẩn hóa tên tài khoản                |")
    print("| 3. Kiểm tra tính hợp lệ của hashtag       |")
    print("| 4. Tìm kiếm và thay thế từ khóa           |")
    print("| 5. Thoát chương trình                     |")
    print("+===========================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1-5.")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-5.")
        continue
    if choice == 1:

        username = input("Nhập tên tài khoản: ").strip()

        if username == "":
            print("Tên tài khoản không được rỗng")
            continue

        video_title = input("Nhập tiêu đề video: ").strip()

        video_description = input("Nhập mô tả video: ").strip()

        if video_description == "":
            print("Mô tả video không được rỗng")
            continue

        hashtags = input("Nhập danh sách hashtag: ")

        # Chuẩn hóa hashtag
        hashtag_list = hashtags.split(",")

        cleaned_hashtags = []

        for tag in hashtag_list:
            tag = tag.strip()

            if tag != "":
                cleaned_hashtags.append(tag)

        hashtag_list = cleaned_hashtags

        # Xử lý dữ liệu
        username_clean = username.strip()

        title_clean = video_title.strip().title()

        description_clean = video_description.strip()

        description_lower = description_clean.lower()

        description_upper = description_clean.upper()

        description_length = len(description_clean)

        word_count = len(description_clean.split())

        # Hiển thị báo cáo
        print("\n========== BÁO CÁO VIDEO ==========")

        print("Tên tài khoản:", username_clean)

        print("Tiêu đề video:", title_clean)

        print("Mô tả video:", description_clean)

        print("Độ dài mô tả:", description_length)

        print("Số lượng từ:", word_count)

        print("Danh sách hashtag:", hashtag_list)

        print("Số lượng hashtag:", len(hashtag_list))

        print("Mô tả chữ thường:", description_lower)

        print("Mô tả chữ hoa:", description_upper)

    elif choice == 2:

        account_name = input("Nhập tên tài khoản TikTok: ").strip()

        if account_name == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized_account = "@" + account_name.lower()

        print("Tên tài khoản ban đầu:", account_name)

        print("Tên tài khoản sau chuẩn hóa:", normalized_account)
    elif choice == 3:

        hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
        if hashtag == "":
            print("Hashtag không được rỗng")
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")

        else:
            valid = True
            for char in hashtag[1:]:

                if not (char.isalnum() or char == "_"):
                    valid = False
                    break

            if valid:
                print("Hashtag hợp lệ")

                hashtag_list.append(hashtag)

                print("Đã thêm hashtag vào danh sách")

                print("Danh sách hashtag hiện tại:", hashtag_list)

            else:
                print("Hashtag chỉ được chứa chữ cái, số hoặc dấu _")
    elif choice == 4:

        if video_description == "":
            print("Chưa có mô tả video để tìm kiếm")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ")

        new_keyword = input("Nhập từ khóa thay thế: ")

        if old_keyword in video_description:

            count_keyword = video_description.count(old_keyword)

            new_description = video_description.replace(
                old_keyword,
                new_keyword
            )

            print("Mô tả sau thay thế:")

            print(new_description)

            print("Số lần xuất hiện:", count_keyword)

        else:
            print("Không tìm thấy từ khóa trong mô tả video")
    elif choice == 5:

        print("Thoát chương trình")

        break