# # class Animal():
# #     def __init__(self,name,type):
# #         self.name = name
# #         self.type = type 
# #         self.speed = 10
# #     def breed(self):
# #         print("Xin chào các bạn nhé!")

# # class Dog(Animal):
# #     def __init__(self,name,type,sound):
# #         super().__init__(name,type)
# #         self.sound = sound
    
# #     #kế thừa chính
# #     # def breed(self):
# #     #     return super().breed()

# #     #kế thừa ghi đề 
# #     def breed(self):
# #         print("Siuuuuu")

# # class Cat(Animal):
# #     def __init__(self, name, type):
# #         super().__init__(name, type)

# # dog_1 = Dog("Husky","Chó cảnh","Gâu Gâu")
# # print(f"Đây là {dog_1.name} thuộc giống {dog_1.type} sủa {dog_1.sound}")
# # print(dog_1.speed)
# # dog_1.breed()


# class A:
#     def show(self):
#         print("Đây là lớp A")


# class B(A):
#     def show(self):
#        return super().show()


# class C(A):
#     def show(self):
#         print("Đây là lớp C")


# class D(B,C):
#     # def show(self):
#     #     print("Đây là lớp D")
#     pass


# obj_d = D()
# print(D.mro())
# # obj_d.show() 
#        
from abc import ABC,abstractmethod 

class Payment(ABC):
    @abstractmethod
    def transaction(self,amount):
        pass 

class PaymentMoMo(Payment):
    def transaction(self,amount):
        print(f"Thanh toán {amount}")
    
class PaymentVNPay(Payment):
    def transaction(self,amount):
        print(f"Thanh toán VN ;{amount}")

momo = Payment()
momo.transaction(200000)
vnpay = Payment()
vnpay.transaction(400000)