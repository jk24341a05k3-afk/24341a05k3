def greet(name):
    return f"Hello,{name}! Welcome to Git and Github."

if __name__=='__main__':
    user_name=input("enter your name:")
    print(greet(user_name))