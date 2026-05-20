name = input("nhập họ tên bệnh nhân")
year = int(input("nhập năm sinh"))
date = int(input("nhập số ngày bị bệnh"))
nhiet_do = float(input("nhập nhiệt độ cơ thể"))
chi_phi = float(input("nhập chi phí khám"))

if name.strip() == "" or year < 2026 or 1900 > year or date < 0 or nhiet_do > 45 or 30 > nhiet_do or chi_phi <= 0 :
    print("lỗi") 
    exit()
age = 2026 - year 
phu_phi = 0.1 * chi_phi 
total_chiphi = chi_phi + phu_phi 
if nhiet_do > 38 and date > 3 :
    status = "nguy hiểm"
elif nhiet_do > 38 :
    status = "sốt cao"
elif nhiet_do > 37.5 :
    status = "sốt vừa"
else :
    status = "bình thường"
if status == "nguy hiểm" :
    if age > 60 :
        thong_bao = ("cấp cứu")
    else : 
        thong_bao = ("bình thường")
else :
    if age > 60 :
        thong_bao = ("ưu tiên cao")
    else :
        thong_bao = ("bình thường")
tt = "cao" if total_chiphi > 500000 else "thấp"
    
print("\n--- THÔNG TIN BỆNH NHÂN ---")
print(f"Họ tên: {name}")
print(f"Tuổi: {age}")
print(f"Tình trạng bệnh: {status}")
print(f"Mức độ ưu tiên: {thong_bao}")
print(f"Tổng chi phí: {total_chiphi:,.0f} VNĐ (Mức phí {tt})")