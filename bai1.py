data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths
def display_kda_ranking(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in player_stats:
        player_name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]
        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)
            kda = calculate_kda(
                kills,
                deaths,
                assists
            )
            print(
                f"{player_name}: KDA = {kda:.2f}"
            )
        except ZeroDivisionError:
            print(
                f"{player_name}: KDA Hoàn hảo (Perfect Game)!"
            )
            continue
        except ValueError:
            print(
                f"{player_name}: Lỗi dữ liệu không hợp lệ!"
            )
            continue

display_kda_ranking(data)
"""
(1) PHÂN TÍCH LỖI (CODE REVIEW)
1. Tại sao chương trình xuất hiện lỗi:
   ZeroDivisionError: division by zero?
- Công thức tính DA là:
  KDA = (Kills + Assists) / Deaths
- Khi xử lý tuyểnthủ ShowMaker:
  Kills = 15
  Assists = 10
  Deaths = 0
- Chương trình thực hiện phép tính:
  (15 + 10) / 0

- Trong Python không thể thực hiện phép chia cho 0 nên phát sinh
  ngoại lệ ZeroDivisioError.

- Do chương trình không sử dụng try-except để xử lý lỗi nên
  chương trình bị dng ngay lập tức và không xử lý các tuyển thủ còn lại.


2. Nếu xóa ShowMakr khỏi danh sách thì khi xử lý Chovy sẽ xuất hiện lỗi gì?

- Dữ liệu ca Chovy:
  ("Chovy", "12", "ba", "5")

- Chương trìnhthực hiện:
  int("ba")

- Hàm int() chỉchuyển đổi được chuỗi số sang kiểu số nguyên.

- Chuỗi "a" không phải dữ liệu số hợp lệ nên Python phát sinh
  ngoại lệ ValueError.

- Thông báo lỗi:
  Valuerror: invalid literal for int() with base 10: 'ba'


3. Đánh giá cách đặt tên biến theo Clean Code.

Các tên biến hiện tại:
- ds
- x
- n
- k
- d
- a

Các tên này quá ngắn và không thể hiện rõ ý nghĩa.

Nên đổi thành:
- ds -> player_stats
- x - player
- n -> player_name
- k - kills
- d - deaths
- a -> assists

Lợi ích:
- Code dễ đọc hơn.
- Dễ bảo trì.
- Dễ review.
- Người khác nhìn vào có thể hiểu ngay mục đích của biến.

4. Lợi ích của việc tách hàm calculate_kda() theo nguyên tắc DRY.
- Tránh lặp lại công thức tính KDA ở nhiều nơi.
- Dễ tái sử dụng.
- Dễ kiểm thử (Unit Test).
- Khi cần thay đổi công thức chỉ sửa một chỗ.
- Mỗi hàm chỉ thực hiện một nhiệm vụ duy nhất.
(2) SỬA LỖI (REFACTORING) VÀ BẪY LỖI (EXCEPTION HANDLING)

- Đổi tên biến theo chuẩn Clean Code.
- Tách công thức tính KDA thành hàm calculate_kda().
- Sử dụng try-except để xử lý:
    + ZeroDivisionError
    + ValueError
- Sử dụng continue để chương trình tiếp tục xử lý các tuyển thủ
  còn lại khi gặp lỗi.
"""