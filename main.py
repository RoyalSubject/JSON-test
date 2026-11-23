import json

with open("quiz.json", encoding="utf-8") as file:
    quiz = json.load(file)

    for question in quiz["questions"]:
        print(question["question"])
        for nr,  option in enumerate(question["options"], 1):
            print(nr, option)
        answer = input("Lägg in svar:")
