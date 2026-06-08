player_manager=[{
  'id':'CT001',
  'full_name':'Nguyễn Quang Hải',
  'math':5,
  'goal':4,
  'construct':4,
  'score':25,
  'classification':'Dự bị chiến lược'
}]

def main():
  print('''
  ------------------ QUẢN LÍ CẦU THỦ -----------------
        1.Hiển thị danh sách cầu thủ
        2.Tiếp nhận cầu thủ mới
        3.Cập nhật thông tin và chỉ số
        4.Xóa cầu thủ(Thanh lí hợp đồng)
        5.Tìm kiếm cầu thủ
        6.Thống kê phân loại phong độ
        7.Thoát chương trình
        ''')

def total_score(math,goal,construct):
  total=math+(goal*3)+(construct*2)
  return total

def classification_player(math,goal,construct):
  total=math+(goal*3)+(construct*2)
  if total < 15:
    title='Cần thanh lý / Cho mượn'
  elif 15 <= total <= 30:
    title='Dự bị chiến lược'
  elif 30 < total <= 50:
    title='Trụ cột đội bóng'
  else:
    title ='Ngôi sao đẳng cấp'
  return title

def display_player():
  print('--------------------------- DANH SÁCH CẦU THỦ-------------------------')
  print(f"|{'MÃ cầu thủ':<10}|{'Họ và tên':<20}|{'Trận đấu':<10}|{'Bàn thắng ':<10}|{'Kiến tạo':<10}|{'Hiệu suất':<10}|{'Phong độ':<20}")
  for i in player_manager:
    print(f"|{i['id']:<10}|{i['full_name']:<20}|{i['math']:<10}|{i['goal']:<10}|{i['construct']:<10}|{i['score']:<10}|{i['classification']:<20}")

def add_player():
  new_player={}
  new_id=input('Mời nhập vào mã cầu thủ: ').strip().upper()
  
  is_duplicate = False
  for player in player_manager:
    if new_id == player['id']:
      is_duplicate = True
      break
      
  if is_duplicate:
    print('Không thể nhập trùng id!!!')
  else:
    new_player['id']=new_id
    new_player['full_name']=input('Mời nhập vào tên cầu thủ: ').strip().title()
    try:
      new_player['math']=int(input('Mời nhập vào số trận đấu: '))
      new_player['goal']=int(input('Mời nhập vào bàn thắng: '))
      new_player['construct']=int(input('Mời nhập vào kiến tạo: '))
      new_player['score']=total_score(new_player['math'],new_player['goal'],new_player['construct'])
      new_player['classification']=classification_player(new_player['math'],new_player['goal'],new_player['construct'])
      player_manager.append(new_player)
      print('Thêm cầu thủ thành công!!!')
    except ValueError:
      print('Vui lòng nhập đúng định dạng số!')

def update_player():
  check_id=input('Mời nhập mã cầu thủ cần cập nhật: ').strip().upper()
  found=False
  for player in player_manager:
    if check_id == player['id']:
      found=True
      try:
        player['math']=int(input('Mời nhập vào số trận đấu: '))
        player['goal']=int(input('Mời nhập vào bàn thắng: '))
        player['construct']=int(input('Mời nhập vào kiến tạo: '))
        player['score']=total_score(player['math'],player['goal'],player['construct'])
        player['classification']=classification_player(player['math'],player['goal'],player['construct'])
        print('Cập nhật cầu thủ thành công!!!')
      except ValueError: 
        print('Vui lòng nhập đúng định dạng số!')
      break
  if not found:
    print(f'Không tìm thấy mã cầu thủ {check_id}')

def del_player():
    check_id = input('Mời nhập mã cầu thủ cần hủy hợp đồng: ').strip().upper()
    found = False  
    for player in player_manager:
        if check_id == player['id']:
            found = True  
            flag = input(f"Chọn Y để hủy hợp đồng với cầu thủ {player['full_name']}: ").strip().upper()
            if flag == 'Y':
                player_manager.remove(player)  
                print('Hủy hợp đồng thành công!!')
            else:
                print('Hủy hợp đồng không thành công!!')
            break
    if not found:
        print(f'Không tìm thấy mã cầu thủ {check_id}')

def statistics_player():
  sum_thanhli=0
  sum_dubi=0
  sum_trucot=0
  sum_ngoisao=0
  for player in player_manager:
    if player['classification']=='Trụ cột đội bóng':
      sum_trucot+=1
    elif player['classification']=='Ngôi sao đẳng cấp':
      sum_ngoisao+=1
    elif player['classification']=='Dự bị chiến lược':
      sum_dubi+=1
    elif player['classification']=='Cần thanh lý / Cho mượn':
      sum_thanhli+=1
  print('-------------- THỐNG KÊ -----------------')
  print(f'|Trụ cột đội bóng|:{sum_trucot}')
  print(f'|Ngôi sao đẳng cấp:{sum_ngoisao}')
  print(f'|Dự bị chiến lược:{sum_dubi}')
  print(f'|Cần thanh lý / Cho mượn:{sum_thanhli}')

def find_player():
  while True:
    try:
      choice=int(input('''
                     1.Tìm kiếm theo mã cầu thủ
                     2.Tìm kiếm theo tên cầu thủ
                     3.Quay lại menu chính
                     Mời nhập vào lựa chọn: '''))
    except ValueError:
      print('Vui lòng nhập số từ 1 đến 3!')
      continue
      
    match choice:
      case 1:
        check_id=input('Mời nhập vào mã cầu thủ cần tìm kiếm: ').upper().strip()
        flag=False
        for player in player_manager:
          if check_id in player['id']:
            if not flag:
              print('----------------------------- THÔNG TIN CẦU THỦ-----------------------------')
              print(f"|{'MÃ cầu thủ':<10}|{'Họ và tên':<20}|{'Trận đấu':<10}|{'Bàn thắng ':<10}|{'Kiến tạo':<10}|{'Hiệu suất':<10}|{'Phong độ':<20}")
            flag=True
            print(f"|{player['id']:<10}|{player['full_name']:<20}|{player['math']:<10}|{player['goal']:<10}|{player['construct']:<10}|{player['score']:<10}|{player['classification']:<20}")
        if not flag:
          print('Không tìm thấy cầu thủ!!!')
      case 2:
        check_name=input('Mời nhập vào tên cầu thủ cần tìm kiếm: ').title().strip()
        flag=False
        for player in player_manager:
          if check_name in player['full_name']:
            if not flag:
              print('----------------------------- THÔNG TIN CẦU THỦ-----------------------------')
              print(f"|{'MÃ cầu thủ':<10}|{'Họ và tên':<20}|{'Trận đấu':<10}|{'Bàn thắng ':<10}|{'Kiến tạo':<10}|{'Hiệu suất':<10}|{'Phong độ':<20}")
            flag=True
            print(f"|{player['id']:<10}|{player['full_name']:<20}|{player['math']:<10}|{player['goal']:<10}|{player['construct']:<10}|{player['score']:<10}|{player['classification']:<20}")
        if not flag:
          print('Không tìm thấy cầu thủ!!!')
      case 3:
        break
      case _:
        print('Lựa chọn không hợp lệ!')

while True:
  main()
  try:
    choice=int(input('Mời nhập vào lựa chọn: '))
  except ValueError:
    print('Dữ liệu nhập vào không hợp lệ!!! Vui lòng nhập lại')
    continue
    
  match choice:
    case 1:
      display_player()
    case 2:
      add_player()
    case 3:
      update_player()
    case 4:
      del_player()
    case 5:
      find_player()
    case 6:
      statistics_player()
    case 7:
      print('Hẹn gặp lại')
      break
    case _:
      print('Dữ liệu nhập vào không hợp lệ!!! Vui lòng nhập lại')