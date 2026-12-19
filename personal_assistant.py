#Rule Based Chat Assistant In Python

import datetime

name= input("Welcome what is your name : ")
presentHour= datetime.datetime.now().hour

if 5 <= presentHour < 12:
    print("Good Morning", name)
elif 12 <= presentHour < 17:
    print("Good Afternoon", name)
elif 17 <= presentHour < 20:
    print("Good Evening", name)
else:
    print("Good Night", name)

print ("Hello! Welcome To Your AI ChatBot Assistant")
print ("You can ask me basic question, Type 'Bye' to exit from the bot")

# Chatbot Memory creation [dictionary of responses ]

responses = {
"hello" : "Hi, Welcome , How can i help you?",
"how are you" : "I am very fine. Thank you",
"who are you" : "I am smart AI Chatbot ",
"motivate me": "Keep Going. Every bug of your project makes you a better developer",
"happy": "Great to hear that!",
"what are the functions in python": "You can watch chapter 7",
"what is my name" :("Your Name :",(str(name))),
}


#Method/function to get response of chatbot

def getResponseOfBot(userQuestion):
    userQuestion= userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
        
    return "I am not able to tell that yet i am sorry. \n I  am still in learning mode .\n I will learn that soon "

# take user input

while True:
    userInput = input("Please ask your question: ")

    if "bye" in userInput.lower():
        print("Bot Response: Goodbye!",name)
        break

    reply = getResponseOfBot(userInput)
    print("Bot Response:", reply)

goodbye = "Have a nice dayyy!!"
print(goodbye, name)
