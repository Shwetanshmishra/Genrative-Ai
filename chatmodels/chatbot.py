# simple prompt , System + user Prompt


from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

load_dotenv()
# Because they make up everything
model = ChatMistralAI(model="mistral-small-latest",temperature=0.9)

print("choose AI mode")
print("press 1 for Angry mode")
print("press 2 for Happy mode")
print("press 3 for sad mode")

choice = int(input("Enter the response :-"))

if choice == 1 :
    mode = "You are an Angry AI agent. You respond agressively and impatiently"    

elif choice == 2:
    mode = " You are a  very funny AI agent. You respond with humor and jokes. "
    
elif choice == 3:
    mode = " You are an Sad AI agent . You respond with sadness "
    
    
messages =[
    SystemMessage(content=mode)
    ]

print("----------------welcome type 0 to exit the application -----------------")
while True:
    
    prompt = input("You :")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0" :
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print(f"Bot : {response.content}")
    
print(messages)