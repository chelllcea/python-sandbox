# DEFINITION OF WHILE
# completes a condition given that the argument within is true. ends process once argument is false.

password = str("love")
attempt = input("please input password... ")

while attempt != password:
    print("try again pls")
    attempt = input()
    

print("i love you")