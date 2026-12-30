from dotenv import load_dotenv
from  langchain.chat_models import init_chat_model

load_dotenv()
model=init_chat_model(  #for openai you jsut directly write model="gpt-5.5"
    "openai/gpt-oss-120b",   
    model_provider="groq",
    temperature=0,
    max_retries=8,
)

# response=model.invoke("tell me how to prepare coffee")
# print(response.content)
