class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


def main():
    print("===== HỆ THỐNG SO SÁNH CHIẾN BINH =====")

    print("\nNhập thông tin chiến binh thứ nhất")
    name1 = input("Tên: ")
    hp1 = int(input("HP: "))
    attack1 = int(input("Attack Power: "))
    armor1 = int(input("Bonus Armor: "))

    print("\nNhập thông tin chiến binh thứ hai")
    name2 = input("Tên: ")
    hp2 = int(input("HP: "))
    attack2 = int(input("Attack Power: "))
    armor2 = int(input("Bonus Armor: "))

    warrior_1 = Warrior(
        name1,
        hp1,
        attack1,
        armor1
    )

    warrior_2 = Warrior(
        name2,
        hp2,
        attack2,
        armor2
    )

    print("\n===== THÔNG TIN CHIẾN BINH =====")

    print(
        f"{warrior_1.name}: "
        f"Power = {warrior_1.get_total_power()}"
    )

    print(
        f"{warrior_2.name}: "
        f"Power = {warrior_2.get_total_power()}"
    )

    print("\n===== KẾT QUẢ SO SÁNH =====")

    if warrior_1 > warrior_2:
        print(
            f"{warrior_1.name} mạnh hơn "
            f"{warrior_2.name}!"
        )

    elif warrior_2 > warrior_1:
        print(
            f"{warrior_2.name} mạnh hơn "
            f"{warrior_1.name}!"
        )

    else:
        print(
            f"{warrior_1.name} và "
            f"{warrior_2.name} có sức mạnh ngang nhau!"
        )


if __name__ == "__main__":
    main()





"""
Tại sao dòng in thông báo xuất trận lại bị lỗi AttributeError?
Lỗi xảy ra vì đối tượng Warrior không được khởi tạo đầy đủ các thuộc tính của lớp cha Character.
Trong hàm khởi tạo của Warrior, lập trình viên chỉ tạo thuộc tính giáp cộng thêm mà quên gọi hàm khởi tạo của lớp cha. 
Vì vậy các thuộc tính như tên nhân vật, máu và sức tấn công không tồn tại trong đối tượng Warrior. 
Khi chương trình cố gắng truy cập tên nhân vật để in ra màn hình, Python không tìm thấy thuộc tính đó và phát sinh lỗi AttributeError.


Lập trình viên đã thiếu cú pháp gì trong hàm khởi tạo của Warrior?
Lập trình viên đã thiếu lời gọi hàm khởi tạo của lớp cha để kế thừa và khởi tạo các thuộc tính chung. 
Đây là bước rất quan trọng khi xây dựng lớp con trong lập trình hướng đối tượng.


Nếu không dùng super thì còn cách nào khác để gọi hàm khởi tạo của Character?
Có. Có thể gọi trực tiếp hàm khởi tạo của lớp Character từ bên trong Warrior thông qua tên lớp cha. 
Tuy nhiên cách này ít linh hoạt hơn và không được khuyến khích bằng việc sử dụng super.
"""