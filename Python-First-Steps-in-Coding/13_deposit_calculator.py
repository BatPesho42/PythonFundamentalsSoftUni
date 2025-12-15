deposit=float(input())
duration=int(input())
interest_rate=float(input())/100
sum=deposit+duration*((deposit*(interest_rate))/12)
print(sum)