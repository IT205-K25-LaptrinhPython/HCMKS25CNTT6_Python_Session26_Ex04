# Abstract Base Class
# Vai trò: Equipment hoạt động như một bản hợp đồng (contract) tối cao nhất cho mọi trang bị 
# trong game. Việc kế thừa từ thư viện ABC (Abstract Base Class) giúp khóa khả năng khởi tạo 
# trực tiếp (không thể gọi Equipment()), tránh việc tạo ra các vật phẩm vô nghĩa không có thuộc 
# tính rõ ràng.
# Tác dụng của @abstractmethod: Bắt buộc tất cả các lớp con kế thừa từ nó (ví dụ như Weapon, 
# MagicSword, hay sau này là Bow, Staff) đều phải tự định nghĩa lại hàm calculate_total_damage(). 
# Nhờ đó, ngăn chặn triệt để lỗi quên định nghĩa công thức tính sát thương của các lập trình viên 
# hậu bối, gây ra crash game ở vòng lặp kiểm tra túi đồ.

# Multiple Inheritance & MRO
# MRO (Method Resolution Order): Thứ tự phân giải phương thức của MagicSword khi khai báo 
# class MagicSword(Weapon, MagicMixin) sẽ là: MagicSword -> Weapon -> Equipment -> ABC -> MagicMixin -> object.
# Giải pháp hàm __init__: Do Weapon và MagicMixin nhận các tham số đầu vào hoàn toàn khác nhau, việc sử dụng 
# super().__init__ có thể gây đứt gãy chuỗi khởi tạo nếu không cẩn thận xử lý kwargs. Giải pháp minh bạch và 
# an toàn nhất ở đây là gọi tường minh hàm khởi tạo của từng lớp cha:
# Weapon.__init__(self, name, base_damage, upgrade_level)
# MagicMixin.__init__(self, magic_power)

# Polymorphism
# Trong vòng lặp duyệt kho đồ (Chức năng 1), máy chủ gọi item.calculate_total_damage() cho tất cả các vật phẩm. 
# Nhờ tính Đa hình (Duck Typing trong Python), hệ thống không cần dùng câu lệnh if type(item) == MagicSword: 
# để phân loại. Mỗi object tự biết cách áp dụng đúng công thức (vật lý hay có thêm phép thuật) của riêng nó.

# Operator Overloading - Pseudocode
# Hàm: __add__(self, other) bên trong lớp Weapon.
# Tham số: self (vũ khí 1) và other (vũ khí 2).
# Kiểu dữ liệu trả về: Trả về một đối tượng (Object) thuộc lớp Weapon.
# Mã giả:
# function __add__(self, other):
#     if other is not an instance of Equipment:
#         throw TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")

#     new_name = "Fusion(" + self.name + " + " + other.name + ")"
#     new_base_damage = self.base_damage + other.base_damage
#     new_upgrade_level = self.upgrade_level + other.upgrade_level

#     return new Weapon(new_name, new_base_damage, new_upgrade_level)


from abc import ABC, abstractmethod

class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass

class Weapon(Equipment):
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        
        new_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade = self.upgrade_level + other.upgrade_level
        
        return Weapon(new_name, new_base_damage, new_upgrade)

class MagicMixin:
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"✨ Vũ khí đang phát sáng rực rỡ bởi ma thuật! ✨")

class MagicSword(Weapon, MagicMixin):
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10) + self.magic_power

def get_positive_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Giá trị phải lớn hơn 0!\n")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập một số hợp lệ!\n")

def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case '1':
                print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
                if not inventory:
                    print("Kho vũ khí hiện đang trống.")
                    print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
                else:
                    print(f"{'STT':<4} | {'Tên vũ khí':<30} | {'Loại':<12} | {'Cấp':<5} | Sát thương tổng")
                    print("-" * 80)
                    for index, item in enumerate(inventory, start=1):
                        item_type = item.__class__.__name__
                        total_dmg = item.calculate_total_damage()
                        print(f"{index:<4} | {item.name:<30} | {item_type:<12} | {item.upgrade_level:<5} | {total_dmg}")

            case '2':
                print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
                name = input("Nhập tên vũ khí: ").title()
                base_damage = get_positive_input("Nhập sát thương gốc: ")
                upgrade_level = get_positive_input("Nhập cấp cường hóa: ")
                
                weapon = Weapon(name, base_damage, upgrade_level)
                inventory.append(weapon)
                
                print("\n>> Rèn vũ khí vật lý thành công!")
                print(f"Tên vũ khí: {weapon.name}")
                print("Loại: Weapon")
                print(f"Cấp cường hóa: {weapon.upgrade_level}")
                print(f"Sát thương tổng: {weapon.calculate_total_damage()}")

            case '3':
                print("\n--- RÈN KIẾM MA THUẬT ---")
                name = input("Nhập tên kiếm ma thuật: ").title()
                base_damage = get_positive_input("Nhập sát thương gốc: ")
                upgrade_level = get_positive_input("Nhập cấp cường hóa: ")
                magic_power = get_positive_input("Nhập sức mạnh phép thuật: ")
                
                magic_sword = MagicSword(name, base_damage, upgrade_level, magic_power)
                inventory.append(magic_sword)
                
                print("\n>> Rèn kiếm ma thuật thành công!")
                print(f"Tên vũ khí: {magic_sword.name}")
                print("Loại: MagicSword")
                print(f"Cấp cường hóa: {magic_sword.upgrade_level}")
                print(f"Sát thương gốc: {magic_sword.base_damage}")
                print(f"Sức mạnh phép thuật: {magic_sword.magic_power}")
                
                phys_dmg = magic_sword.base_damage + (magic_sword.upgrade_level * 10)
                total_dmg = magic_sword.calculate_total_damage()
                
                print(f"Sát thương tổng: {total_dmg}")
                print("Giải thích phép tính:")
                print(f"Sát thương vật lý = {magic_sword.base_damage} + {magic_sword.upgrade_level} * 10 = {phys_dmg}")
                print(f"Sát thương phép  = {magic_sword.magic_power}")
                print(f"Sát thương tổng = {phys_dmg} + {magic_sword.magic_power} = {total_dmg}")

            case '4':
                print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                else:
                    w1 = inventory[0]
                    w2 = inventory[1]
                    
                    print("Vũ khí thứ nhất:")
                    print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage()}\n")
                    print("Vũ khí thứ hai:")
                    print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage()}\n")
                    
                    try:
                        if w1 > w2:
                            print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
                        elif w2 > w1:
                            print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
                        else:
                            print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")
                    except TypeError as e:
                        print(f"Lỗi Thẩm Định: {e}")

            case '5':
                print("\n--- DUNG HỢP VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                else:
                    print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
                    w1 = inventory[0]
                    w2 = inventory[1]
                    
                    print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage()}")
                    print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương gốc: {w2.base_damage}\n")
                    
                    try:
                        new_weapon = w1 + w2
                        
                        inventory.pop(0)
                        inventory.pop(0)
                        inventory.insert(0, new_weapon)
                        
                        print(">> Dung hợp vũ khí thành công!")
                        print(f"Đã xóa khỏi kho: {w1.name}")
                        print(f"Đã xóa khỏi kho: {w2.name}\n")
                        
                        print(f"Vũ khí mới: {new_weapon.name}")
                        print("Loại: Weapon")
                        print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
                        print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")
                        
                        base_dmg = w1.base_damage + w2.base_damage
                        print("Giải thích:")
                        print(f"Base damage mới = {w1.base_damage} + {w2.base_damage} = {base_dmg}")
                        print(f"Cấp cường hóa mới = {w1.upgrade_level} + {w2.upgrade_level} = {new_weapon.upgrade_level}")
                        print(f"Sát thương tổng = {base_dmg} + {new_weapon.upgrade_level} * 10 = {new_weapon.calculate_total_damage()}")
                        
                    except TypeError as e:
                        print(f"Lỗi Dung Hợp: {e}")

            case '6':
                print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
            
            case _:
                print("\nLựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6.")

if __name__ == "__main__":
    main()