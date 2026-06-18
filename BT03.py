from abc import ABC, abstractmethod


class Champion(ABC):
    """
    Abstract base class for all champions.
    """

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Calculate champion skill damage.
        """
        pass

    def get_combat_power(self):
        """
        Calculate total combat power.
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        """
        Support champion + champion
        and champion + number.
        """
        if isinstance(other, Champion):
            return (
                self.get_combat_power()
                + other.get_combat_power()
            )

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        """
        Support number + champion.
        """
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()

        return NotImplemented

    def __gt__(self, other):
        """
        Compare combat power.
        """
        return (
            self.get_combat_power()
            > other.get_combat_power()
        )


class Warrior(Champion):
    """
    Warrior champion.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = (
            shield_bonus
            if shield_bonus > 0
            else 100
        )

    def calculate_skill_damage(self):
        """
        Warrior skill damage.
        """
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """
    Mage champion.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = (
            ability_power
            if ability_power > 0
            else 1.0
        )

    def calculate_skill_damage(self):
        """
        Mage skill damage.
        """
        return self.base_atk * self.ability_power


def find_champion(champion_pool, champion_id):
    for champion in champion_pool:
        if champion.champion_id == champion_id:
            return champion

    return None


def display_pool(champion_pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(
        f"{'Mã':<8}"
        f"{'Tên tướng':<22}"
        f"{'Hệ':<12}"
        f"{'HP':<8}"
        f"{'ATK':<8}"
        f"{'Chỉ số riêng':<20}"
        f"{'Chiến lực'}"
    )

    print("-" * 100)

    for champion in champion_pool:

        if isinstance(champion, Warrior):
            role = "Warrior"
            stat = f"Armor: {champion.shield_bonus}"

        else:
            role = "Mage"
            stat = f"Mana: {champion.ability_power}"

        print(
            f"{champion.champion_id:<8}"
            f"{champion.name:<22}"
            f"{role:<12}"
            f"{champion.base_hp:<8}"
            f"{champion.base_atk:<8}"
            f"{stat:<20}"
            f"{champion.get_combat_power():.0f}"
        )

    print("-" * 100)


def add_champion(champion_pool):
    try:
        print("\n1. Warrior")
        print("2. Mage")

        champion_type = input(
            "Chọn hệ tướng: "
        )

        champion_id = input(
            "Nhập mã tướng: "
        ).strip()

        if find_champion(
            champion_pool,
            champion_id
        ):
            print("Mã tướng đã tồn tại!")
            return

        name = input(
            "Nhập tên tướng: "
        )

        base_hp = int(
            input("Nhập HP: ")
        )

        base_atk = int(
            input("Nhập ATK: ")
        )

        if champion_type == "1":

            shield_bonus = int(
                input("Nhập Armor: ")
            )

            champion = Warrior(
                champion_id,
                name,
                base_hp,
                base_atk,
                shield_bonus
            )

            print(
                "\nThêm tướng Warrior thành công!"
            )

        elif champion_type == "2":

            ability_power = float(
                input(
                    "Nhập Ability Power: "
                )
            )

            champion = Mage(
                champion_id,
                name,
                base_hp,
                base_atk,
                ability_power
            )

            print(
                "\nThêm tướng Mage thành công!"
            )

        else:
            print("Lựa chọn không hợp lệ!")
            return

        champion_pool.append(champion)

        print(
            f"Mã: {champion.champion_id}"
            f" | Tên: {champion.name}"
            f" | Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

    except ValueError:
        print(
            "Dữ liệu nhập không hợp lệ!"
        )


def compare_champions(champion_pool):
    print(
        "\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---"
    )

    first_id = input(
        "Nhập mã tướng thứ nhất: "
    )

    second_id = input(
        "Nhập mã tướng thứ hai: "
    )

    champion_1 = find_champion(
        champion_pool,
        first_id
    )

    champion_2 = find_champion(
        champion_pool,
        second_id
    )

    if champion_1 is None:
        print(
            f"Mã tướng {first_id} "
            f"không hợp lệ, bỏ qua!"
        )
        return

    if champion_2 is None:
        print(
            f"Mã tướng {second_id} "
            f"không hợp lệ, bỏ qua!"
        )
        return

    print(
        f"\n{champion_1.champion_id}"
        f" - {champion_1.name}"
        f" | Chiến lực: "
        f"{champion_1.get_combat_power():.0f}"
    )

    print(
        f"{champion_2.champion_id}"
        f" - {champion_2.name}"
        f" | Chiến lực: "
        f"{champion_2.get_combat_power():.0f}"
    )

    if champion_1 > champion_2:
        print(
            f"\nKết quả: "
            f"{champion_1.champion_id}"
            f" - {champion_1.name}"
            f" mạnh hơn "
            f"{champion_2.champion_id}"
            f" - {champion_2.name}"
        )

    elif champion_2 > champion_1:
        print(
            f"\nKết quả: "
            f"{champion_2.champion_id}"
            f" - {champion_2.name}"
            f" mạnh hơn "
            f"{champion_1.champion_id}"
            f" - {champion_1.name}"
        )

    else:
        print("Hai tướng ngang sức.")


def calculate_team_power(champion_pool):
    print(
        "\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---"
    )

    ids = input(
        "Nhập danh sách mã tướng: "
    )

    ids = [
        champion_id.strip()
        for champion_id in ids.split(",")
    ]

    team = []

    for champion_id in ids:

        champion = find_champion(
            champion_pool,
            champion_id
        )

        if champion is None:
            print(
                f"Mã tướng "
                f"{champion_id}"
                f" không hợp lệ, bỏ qua!"
            )
            continue

        team.append(champion)

    if not team:
        print(
            "Không có tướng hợp lệ!"
        )
        return

    print("\nDanh sách đội hình:")

    total_power = 0

    for index, champion in enumerate(
        team,
        start=1
    ):

        print(
            f"{index}. "
            f"{champion.champion_id}"
            f" - {champion.name}"
            f" | Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

        total_power += champion

    print(
        f"\nTổng chiến lực đội hình: "
        f"{total_power:.0f}"
    )


def main():

    champion_pool = [
        Warrior(
            "WAR01",
            "Rikkei Knight",
            1200,
            300,
            150
        ),
        Warrior(
            "WAR02",
            "Steel Guardian",
            1500,
            250,
            200
        ),
        Mage(
            "MAG01",
            "Rikkei Wizard",
            800,
            500,
            2.0
        )
    ]

    while True:

        print(
            "\n===== RIKKEI RPG AUTO-BATTLER ====="
        )
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ mới")
        print("3. So sánh quân cờ")
        print("4. Tính tổng chiến lực")
        print("5. Thoát")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            display_pool(champion_pool)

        elif choice == "2":
            add_champion(champion_pool)

        elif choice == "3":
            compare_champions(
                champion_pool
            )

        elif choice == "4":
            calculate_team_power(
                champion_pool
            )

        elif choice == "5":
            print(
                "\nCảm ơn bạn đã sử dụng "
                "Rikkei RPG - Auto-Battler Manager!"
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


if __name__ == "__main__":
    main()




"""
1. Sơ đồ cấu trúc kế thừa
Champion là lớp trừu tượng (Abstract Base Class).
Warrior và Mage kế thừa từ Champion.
Mọi Champion đều có:
champion_id
name
base_hp
base_atk
Mỗi lớp con phải tự cài đặt calculate_skill_damage().


2. Phân tích tính đa hình (Polymorphism)
Phương thức calculate_skill_damage() thể hiện tính đa hình vì:
Lớp Champion chỉ định nghĩa khuôn mẫu.
Mỗi lớp con triển khai khác nhau.


"""