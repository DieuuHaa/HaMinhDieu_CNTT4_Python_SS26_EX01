# 1
# bị văng lỗi AttributeError vì trong Warrior.__init__() ko gọi hàm khởi tạo của lớp cha Character nên các thuộc tính name, hp, attack_power ko dc tạo ra
# nếu ko dùng super() thì có thể gọi trưc tiếp = cách Character.__init__(self, name, hp, attack_power)
# nếu lỗi 1 đc sửa thì dòng if w1 >w2 sẽ đc tbao là TypeError: '>' not supported between instances of 'Warrior' and 'Warrior' bởi vì không biêt so sánh 2 đtuong theo những tiêu chí nào
# cần thêm dunder method; def __gt__(self, other): , hàm __gt__ này nhận 2 tso self và other để định nghĩa cách so sánh

# 2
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

w1 = Warrior("Arthur", 1000, 150, 50)      # 200
w2 = Warrior("Lancelot", 900, 180, 10)     # 190
print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")