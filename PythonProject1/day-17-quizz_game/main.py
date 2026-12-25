#class name has first letter capitalize
class User:
    # for initializing attributes
    def __init__(self,user_id,username):
        self.id = user_id
        self.username = username
        self.followers = 0
        self.following = 0

    def follow(self,user):
        user.followers += 1
        self.following += 1


#creating object of class
user_1 = User("001","Dinesh")
user_2 = User("002","Singh")

# attribute for the class object

print(f"id = {user_1.id}")
print(f"username = {user_1.username}")
print(f"you have {user_1.followers} followers")

user_1.follow(user_2)
print(user_1.followers)
print(user_1.following)
print(user_2.followers)
print(user_2.following)



# or you can also print like this

print(user_2.id)
print(user_2.username)
print(user_2.followers)