print("Are you an introvert or an extrovert? Let's find out 😊")

proceed_to_the_game = input("Type 'Play' if ready ka na ").lower()
if proceed_to_the_game == "play":
    print("Okay!! Continue")
else:
    print("Dahil hindi ka sumunod, I quitted the game for you ¯_(ツ)_/¯")
    quit()

personality_type = ["introvert", "extrovert"]

intro = 0
extro = 0

options = ["yes", "no"]

print("Type 'Yes' if you do these things and 'No' if not")

while True:
    answer = input("1. At parties, I'm usually right in the mix, talking to everyone. ").lower()
    if answer == "yes":
        extro += 1
        break
    if answer == "no":
        intro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("2. I find it hard to join conversations. ").lower()
    if answer == "yes":
        intro += 1
        break
    if answer == "no":
        extro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("3. I prefer people and things over thoughts and ideas. ").lower()
    if answer == "yes":
        extro += 1
        break
    if answer == "no":
        intro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("4. Thinks things through before speaking. ").lower()
    if answer == "yes":
        intro += 1
        break
    if answer == "no":
        extro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("5. Talks more than listens. ").lower()
    if answer == "yes":
        extro += 1
        break
    if answer == "no":
        intro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("6. I enjoy spending time alone. ").lower()
    if answer == "yes":
        intro += 1
        break
    if answer == "no":
        extro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("7. I feel energized after talking to people. ").lower()
    if answer == "yes":
        extro += 1
        break
    if answer == "no":
        intro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("8. I need time before speaking to people. ").lower()
    if answer == "yes":
        intro += 1
        break
    if answer == "no":
        extro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("9. Loves being in large groups. ").lower()
    if answer == "yes":
        extro += 1
        break
    if answer == "no":
        intro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

while True:
    answer = input("10. Prefers working in quiet, independent environment. ").lower()
    if answer == "yes":
        intro += 1
        break
    if answer == "no":
        extro += 0
        break

    if answer not in options:
        print('Beh "yes" "or "no" lang ang choices, walang ' + answer + ',' + " ulit")
        continue

if intro > extro:
    print("Hmm... it says that you are an Introvert")
else:
    print("Hmm... it says that you are an Extrovert")

print("Congratulations on discovering something about yourself!")
print("Huwag mo to ijudge, hindi ito libro, for the purpose of my learning only. Period.")