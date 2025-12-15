FACEBOOK = 150
INSTAGRAM = 100
REDDIT = 50

tabs = int(input())
salary = int(input())

salary_lost = False

for _ in range (tabs):
    tab_name = input()

    if tab_name == 'Facebook':
        salary -= FACEBOOK

    elif tab_name == 'Instagram':
        salary -= INSTAGRAM

    elif tab_name == 'Reddit':
        salary -= REDDIT

    if salary <= 0:
        salary_lost = True
        break

if salary_lost == True:
    print('You have lost your salary.')

else:
    print(salary)