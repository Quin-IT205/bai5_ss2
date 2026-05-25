import sys
full_name = input('Nhập họ và tên bệnh nhân: ').strip();
if full_name.strip() == '':
    print('Tên không hợp lệ');
    sys.exit()


age = int(input("Nhập tuổi của bệnh nhân: "));
if age < 0 or age > 150 or age == '':
    print('Tuổi nằm ngoài vi phạm con người');
    sys.exit()

spO2 = float(input('Nhập nồng độ oxi trong máu: '));
if spO2 < 0 or spO2 > 100:
    print('Nồng độ oxi không hợp lệ')
    sys.exit()


heart_rate = int(input('Nhập nhịp tim: '));
if heart_rate < 40 or heart_rate > 200:
    print('Nhịp tim không hợp lệ');
    sys.exit()

health_insurance  = input('Có thẻ bảo hiểm y tế không? (yes/no): ').strip().lower();
if health_insurance != 'yes' and health_insurance != 'no':
    print('Chỉ được nhập yes/no');
    sys.exit()





print('\n \n Phiếu Khám Bệnh Điện Tử');
print('Tên bệnh nhân:', full_name);
print('Tuổi:', age);
if spO2 < 90 or heart_rate > 120:
    print('Phân luồng: Báo động ĐỎ (Cấp cứu khẩn)');
elif (spO2 >= 90 and spO2 <= 95) and (heart_rate >= 100 and heart_rate <=120 ):
    print('Phân luồng: Báo động VÀNG (Theo dõi sát)');
else:
    print('Phân luồng: XANH (Khám thường)');


if age < 6 or age >= 80:
    print('Viện phí: Miễn phí');
else:
    if health_insurance == 'yes':
        print('Viện phí giảm 50%: 250,000 VNĐ');
    else:
        print('Viện phí thu 100%: 500,000 VNĐ');



print('\n\n Log hệ thống');
print(f'full_name: kiểu dữ liệu', {type(full_name).__name__});
print(f'age: kiểu dữ liệu', {type(age).__name__});
print(f'spO2: kiểu dữ liệu', {type(spO2).__name__});
print(f'heart_rate: kiểu dữ liệu', {type(heart_rate).__name__});
print(f'health_insurance: kiểu dữ liệu', {type(health_insurance).__name__});