# class student:
#     def details(self,name,marks):

#         if marks>40:
#             result="pass"
#             print(result)
#             print(name,marks)
#         else:
#             print("fail")
# s1=student()
# s2=student()
# s1.details("rvs",88) 


# #syntax
# class classname:
#     def method_name(self):
#         print("message")



#with constructor
class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def details(self):
        if self.marks>40:
            result="pass"
            print(result)
            print(self.name,self.marks)
        else:
            print("fail") 

        print("\n student name:",self.name)
        print("student marks:",self.marks)
        print("student result:",result) 

name=input("enter name:")
marks=int(input("enter marks:"))                      
s1=student(name,marks)
s1.details()    

