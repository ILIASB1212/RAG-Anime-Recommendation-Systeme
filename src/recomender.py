from langchain_groq import ChatGroq
from langchain_classic.chains import RetrievalQA
from langchain_classic.memory import ConversationBufferMemory  
from src.prompt_template import get_anime_prompt
from dotenv import load_dotenv


load_dotenv()


class AnimeRecomender:
    def __init__(self,retriver,api_key,model_name):

        self.llm=ChatGroq(api_key=api_key,model=model_name,temperature=0)
        self.prompt=get_anime_prompt()

        self.retrival_qa = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriver,
            chain_type_kwargs={
                "prompt": self.prompt  # This prompt MUST have {chat_history} inside it
            }
        )
        
    def get_recomendation(self,ask:str):
        result = self.retrival_qa({"query": ask})
        return result["result"]
    
