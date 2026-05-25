name_patient = input('Hãy nhập tên:');
age = int(input('Hãy nhập tuổi:'));

if name_patient == '' or age < 0:
    print('Vui lòng nhập đúng')
    
else:
    if age < 6:
        print('ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi');
    elif age > 80:
        print('ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa');
    else:
        print('KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.')

       