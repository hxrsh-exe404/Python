# normal way
movies = []
mov1 = input("enter 1st movie : ")
movies.append(mov1)

mov2 = input("enter 2nd movie : ")
movies.append(mov2)

mov3 = input("enter 3rd movie : ")
movies.append(mov3)

print(movies)



# can also --> with less variable
movies = []
mov = input("enter 1st movie : ")
movies.append(mov)

mov = input("enter 2nd movie : ")
movies.append(mov)

mov = input("enter 3rd movie : ")
movies.append(mov)

print(movies)



# directly append also 
movies = []
movies.append(input("enter 1st movie : "))
movies.append(input("enter 2nd movie : "))
movies.append(input("enter 3rd movie : "))

print(movies)