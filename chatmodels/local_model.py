# ------------------- used to download model locally and use it -------------

from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint,HuggingFacePipeline


llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 512,
        "repetiton_penalty":1.03,
    },
)

chat_model = ChatHuggingFace(llm=llm)

result = chat_model.invoke("What is Data Science?")

print(result.content)

