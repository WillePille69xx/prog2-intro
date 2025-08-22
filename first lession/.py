Grade = "" 

best_font= "Comic Sans"

while True:
    answer = input("What is the best font: ")
    if answer == best_font: # ... This will make it so that you get C if you spell with lower case.
        print("You're Right! Good Job. :)")
        Grade = "A"
        print(f"Grade: " + Grade)
    else:
        print("It's the Worst Answer I've ever heard.")
        Grade = "C"
        print(f"Grade: " + Grade)
        print("TRY AGAIN >:(")

    