# ở bài này thì lỗi nằm ở toán tử or 
# vì hệ thống yêu cầu cả 2 ddkien phải đúng 
#nhưng or lại chỉ cần 1 trong 2 ddkien đúng nên sai thay vào đó ta dùng and
# sửa code như sau
print("--- BLOOD DONOR SCREENING SYSTEM ---")

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    if donor_age < 18:
        print("Result: NOT ELIGIBLE - Donor must be at least 18 years old.")
    elif donor_weight < 50:
        print("Result: NOT ELIGIBLE - Donor weight must be at least 50 kg.")