from dotenv import load_dotenv
import os
load_dotenv()

# ways to load models 


# (OPEN AI)
# --------------------- 1 ----------------------------

# from langchain.chat_models import init_chat_model


# model = init_chat_model("gpt-4.1")

# respone=model.invoke("What is Brazil chance of winning fifa world cup and india chance sof playing in 2034 fifa world cup")
# print(respone.content)  #content ---> To find the main response or best response


# ---------------2 -----------------------------------

# from langchain_openai import ChatOpenAI

# model = ChatOpenAI(model="gpt-5.5")

# response = model.invoke("Best places to travel in kerla?")

# print(response.content)



# (Gemini AI)
#------------------------3 -----------------------

# from langchain.chat_models import init_chat_model

# model = init_chat_model("gemini-2.5-flash-lite")

# response = model.invoke("What is Machine learning ?")

# print(response.content)


#------------------------  4 ---------------------------


# from langchain_google_genai import ChatGoogleGenerativeAI

# model = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

# response = model.invoke("What is Machine learning ?")

# print(response.content)

# (GROQ)

# -------------------------- 5 ------------------

# from langchain_groq import ChatGroq

# model = ChatGroq(model="llama-3.3-70b-versatile")

# respone =  model.invoke("What is Deep learning?")

# print(respone.content)





# MISTRAL


from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model="mistral-small-latest " , temperature = 0.1  )

response = model.invoke(" what is Hugging Face definition and workings in bullets point ?")

print(response.content)