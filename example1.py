# person={

# }

# name=input('name= ')
# age=input('age=')

# person[name]=age;

# print(person);

# person={

# }

# while True :
#     name=input('name: ')
#     age=input('age :')
#     person[name]=age;

#     another=input('another : y/n')
#     if another=='y':
#         continue;
#     else :
#         break;

# print();

# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :')

#     person[name]=[age]

#     another=input('another y/n')
#     if another == 'y':
#         continue;
#     else :
#         break;

# print(person);

# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :')

#     person[name]=age

#     another=input('another y/n')

#     if another=='y' :
#         continue;
#     else :
#         break;

# print(person.items());


# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :')
#     person[name]=age

#     another=input('another y/n')
#     if another=='y':
#         continue;
#     else :
#         break;

# for (key,value) in person.items():
#     print(f'{key} is {value} years old');

# person={

# }

# while True :
#     name=input('name : ')
#     age=input('age :')
#     person[name]=age

#     another=input('another y/n')
#     if another == 'y':
#         continue;
#     else :
#         break;
# for (key,value) in person.items():
#     print(f'{key} is {value} years old');


# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :')
#     person[name]=age

#     another=input('another y/n')

#     if another == 'y':
#         continue;
#     else :
#         break

# ages=list(person.values())
# print (ages);

# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :') 
#     person[name]=age 

#     another=input('another y/n')
#     if another == 'y':
#         continue;
#     else :
#         break ;

# ages=list(person.values())
# print(ages);

# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :')
#     person[name]=age

#     another=input('another y/n')
#     if another == 'y':
#         continue ;
#     else :
#         break ;

# ages=list(person.values()) #[20,40,20]

# for age in set(ages):
#     count=ages.count(age)
#     print(f'{age} years old - {count}');

# person={

# }

# while True :
#     name=input('name :')
#     age=input('age :')
#     person[name]=age
#     another=input('another y/n')
#     if another == 'y' :
#         continue;
#     else :
#         break ;

# ages=list(person.values()) #ages=[20,40,20]

# for age in set(ages) :
#     count=ages.count(age)
#     print(f'{age} years old - {count}');

# person={

# }

# while True:
#     name=input('name :')
#     age=input('age :')
#     person[name]=age
#     another=input('another y/n')
#     if another == 'y' :
#         continue;
#     else :
#         break ;

# ages=list(person.values()) #ages=[20,40,20]

# for age in set(ages):
#     count=ages.count(age)
#     print(f'{age} years old - {count}');


person={

}

while True :
    name=input('name :')
    age=input('age :')
    person[name]=age
    another=input('another y/n')
    if another == 'y':
        continue;
    else:
        break;

ages=list(person.values()) #20,40,20
for age in set(ages):
    count=ages.count(age)
    print(f'{age} years old - {count}');



# 10 years old - 2