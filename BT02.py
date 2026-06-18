from abc import ABC, abstractmethod


class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass


class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


def main():
    print("--- LOADING TRẬN ĐẤU ---")

    team_heroes = [
        Mage(),
        Assassin()
    ]

    print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

    print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")

    for hero in team_heroes:
        hero.use_ultimate()


if __name__ == "__main__":
    main()



"""
Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính Đa hình như thế nào?
Đây là ví dụ điển hình của tính Đa hình (Polymorphism). 
Vòng lặp không cần biết đối tượng hiện tại là Pháp Sư hay Sát Thủ. 
Hệ thống chỉ cần gọi chung một phương thức là use_ultimate(). 
Khi chạy, Python sẽ tự động tìm phiên bản phương thức phù hợp với từng đối tượng thực tế. 
Nhờ vậy chương trình không cần sử dụng nhiều câu lệnh if/else để kiểm tra loại nhân vật, giúp mã nguồn ngắn gọn, dễ mở rộng và dễ bảo trì.


Tại sao đối tượng Assassin vẫn được tạo thành công và chỉ báo lỗi khi giao tranh?
Trong thiết kế cũ, lớp Hero chỉ sử dụng NotImplementedError bên trong hàm use_ultimate(). Điều này không ngăn cản việc tạo đối tượng Assassin.
Vì Assassin vẫn kế thừa từ Hero nên Python cho phép khởi tạo đối tượng bình thường và đưa vào danh sách nhân vật của trận đấu.
Lỗi chỉ xuất hiện khi hệ thống bắt đầu giao tranh và vòng lặp gọi đến hero.use_ultimate() của đối tượng Assassin. 
Lúc này Python không tìm thấy phiên bản được ghi đè trong Assassin nên chạy vào hàm của lớp Hero và ném ra NotImplementedError.
"""