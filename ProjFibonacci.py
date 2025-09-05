
num3=0

def run():
    num5=int(input("How many numbers of the Fibonacci sequence would you like?.  "))
    
    def fibonacci(numb1,numb2,numb3,num3):
        if num3<numb3:
            num2=numb1+numb2
            num1=numb2
            num3=num3+1
            print(num2)
            fibonacci(num1,num2,num5,num3)

        else:
            run()

    fibonacci(0,1,num5,0)

run()