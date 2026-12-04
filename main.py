import json

poäng = 0

with open("quiz.json", encoding="utf-8") as file:
    quiz = json.load(file)

    for question in quiz["questions"]:
        print(question["question"])
        for nr,  option in enumerate(question["options"], 1):
            print(nr, option)

        answer = int(input("Lägg in svar:"))

        if answer == question["correctAnswer"]:
            print("ayyyyy")
            poäng += 1
        else:
            print("aww hell naww")
        
        print("du har:", poäng)
print("Du fick", poäng, "av 5")
        
