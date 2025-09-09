import time 

ingredients = ["eggs", "flour", "milk", "butter"]

score = 0 
print("You will attempt to guess three ingredients of this recipe. Get ready!")
time.sleep(2) 

for i in range(3): 
    guess = input("Please enter first ingredient: ")
    if guess in ingredients:
        print("Correct guess!")
        score += 1
    else: 
        print("Uh oh! Incorrect")

print("Game over! Your score is: " + str(score) + " points")
print("This is what the list looks like: " + str(ingredients))
