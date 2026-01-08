def hello():
    return "Hello"
def fine():
    return "I am fine"
def name():
    return "My name is chatbot"
def joke():
    return " Why did the computer go to the hospital? because it caught a virus!!!"
def calculator(a,b,operation):
    if operation=="add":
        return a+b
    elif operation=="subtract":
        return a-b
    elif operation=="multiply":
        return a*b
    elif operation=="divide":
        if b==0:
            return "Zero divition error"
        return a/b
    else:
        print("invaild operation")

def chatbot():
    print("Hello how can i help you")
    print("I will help you for your calculations")
    while True:
      user = input("you:").lower().strip()
      if user=="bye":
        print ("Good bye!")
        break
      elif user in ["hello","hi"]:
        print ("chatbot: ",hello())
      elif user=="how are you":
        print("chatbot:",fine())
      elif user=="what is your name":
        print("chatbot: ",name())
      elif user=="tell me one joke":
        print("chatbot: ",joke())
      elif user=="calculator":
        try:
               a=int(input("Enter a number 1: "))
               b= int(input("Enter a number 2: "))
               op=input("Enter you option like add,subtract,multiply,divide: ").lower()
               print ("calculation: ",calculator(a,b,op))
        except ValueError:
               print("Please enter a valid value")

      else:
           print("I cann't understand")
           print("I will help for your calculation and basic conversation like tell jokes ")
chatbot()

               
                

