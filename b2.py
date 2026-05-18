
# print("--- BLOOD DONOR SCREENING SYSTEM ---")
# donor_age = int(input("Enter donor's age: "))
# donor_weight = float(input("Enter donor's weight (kg): "))

# # Hệ thống kiểm tra điều kiện hiến máu
# if donor_age >= 18 or donor_weight >= 50:
#     print("Result: ELIGIBLE. Please proceed to the blood donation room.")
# else:
#     print("Result: NOT ELIGIBLE. Thank you for your interest.")


# phân tích lỗi 
# do điều kiện bắt buộc cả 2 tiêu chí cần đạt chuẩn nên thay vì dùng or thì phải đổi là and 

# dò luồng
#  Hệ thống kiểm tra điều kiện hiến máu
# if donor_age = 16 and donor_weight = 55 :
#     print("Result: ELIGIBLE. Please proceed to the blood donation room.")
# else:
#     print("Result: NOT ELIGIBLE. Thank you for your interest.")


# sự khác nhau giữa 2 toán tử có thể hiểu như sau
# and là bắt buộc 2 tiêu chí đúng điều kiện thì mới là true
# or thì chỉ cần 1 trong 2 tiêu chí đúng điều kiện thì trả về true

# sửa lỗi
# sửa

print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
