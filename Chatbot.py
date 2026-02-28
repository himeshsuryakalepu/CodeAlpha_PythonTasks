def chatbot(user) :
    if user in ["hello", "hi","hey"]:
        print("Bot : Hello Nice to meet you\n")
    elif user in ["what is your name"]:
        print("Bot : My name is Dora")
    elif user in ["how are you", "how do you do","how are you doing"]:
        print("Bot : I am fine , thanks for your concern\n")
    elif user in ["how can you help to me","how can u help to me","what can you do","what can you do for me"]:
        print("Bot : I can chat with you on basic question\n")
    elif user in ["what are you doing"]:
        print("Bot : I am chating with you\ndon't be angry it's just a joke")
    elif user in ["can you do any task for me"]:
        print("Bot : No;just i can answer few questions")
    elif user in ["good morning"]:
        print("Bot : Good morning")
    elif user in ["good night"]:
        print("Bot : Good night")
        print("      Do u want exit chat then say bye")
    elif user in ["i love you","i love u"]:
        print("Bot : I love you too...")
    elif user in ["i hate you"]:
        print("Bot : Why?What i did?Please tell me")
    elif user in ["are you human or computer"]:
        print("Bot : I am just a basic chatbot to chat with you")
    elif user == "bye":
        print("Bot : Bye")
        print("      Please visit again\n")
    else :
        print("Bot : Please enter valid input\n")
def main() :
    print("Welcome to the Rule based chatbot\n")
    print("You can ask basic question\n")
    print("Enter bye to end the conversation\n")
    while(True):
        user = input("user : ").lower()
        chatbot(user)
        if user == "bye":
            break
print("Bot : Enter hi to start the conversation ")
run = input("user : ").lower()
while(run == "hi"):
    main()
    print("Do u want to chat again with chatbot then enter hi otherwise no")
    run = input("user : ").lower()
    
