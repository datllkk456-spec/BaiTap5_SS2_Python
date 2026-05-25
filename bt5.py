# Bảng dữ liệu:
# patient_name   -> Họ tên bệnh nhân         -> str
# patient_age    -> Tuổi bệnh nhân           -> int
# spo2_level     -> Nồng độ oxy máu          -> int
# heart_rate     -> Nhịp tim                 -> int
# has_insurance  -> Có BHYT hay không        -> str


# Pseudocode:
# B1: Nhập thông tin bệnh nhân
# B2: Ép kiểu dữ liệu
# B3: Phân luồng y khoa
# B4: Tính viện phí
# B5: In phiếu khám
# B6: In log hệ thống

print(" KIOSK KHÁM BỆNH TỰ PHỤC VỤ ")

patient_name = input("Nhập họ tên bệnh nhân (Ví dụ: Nguyễn Văn A): ");

patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "));

spo2_level = int(input("Nhập chỉ số SpO2 % (Ví dụ: 98): "));

heart_rate = int(input("Nhập nhịp tim bpm (Ví dụ: 80): "));

has_insurance = input("Bạn có thẻ BHYT không? (Chỉ nhập yes hoặc no): ");

if (spo2_level < 90 or heart_rate > 120):
    triage_result = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"
elif(90 <= spo2_level <= 95 or 100 <= heart_rate <= 120):
    triage_result = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"
else:
    triage_result = "XANH - KHÁM THƯỜNG"

base_fee = 500000

if (patient_age < 6 or patient_age >= 80):
    medical_fee = 0

elif (has_insurance == "yes"):
    medical_fee = base_fee * 0.5

else:
    medical_fee = base_fee

print(" PHIẾU KHÁM BỆNH ĐIỆN TỬ ");

print("Họ tên bệnh nhân :", patient_name);
print("Tuổi              :", patient_age);
print("SpO2              :", spo2_level, "%");
print("Nhịp tim          :", heart_rate, "bpm");
print("BHYT              :", has_insurance);
print("Phân luồng        :", triage_result);
print("Tạm ứng viện phí  :", medical_fee, "VNĐ");

print();
print("--- LOG HỆ THỐNG ---");
print("patient_name  =", type(patient_name));
print("patient_age   =", type(patient_age));
print("spo2_level    =", type(spo2_level));
print("heart_rate    =", type(heart_rate));
print("has_insurance =", type(has_insurance));