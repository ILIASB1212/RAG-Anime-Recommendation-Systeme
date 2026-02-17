from src.vectore_store import VectoreStoreBuilder
from src.data_loader import AnimeDataLoader
from src.recomender import AnimeRecomender
from src.prompt_template import get_anime_prompt
from config.config import GROQ_API_KEY,MODEL
from utils.logger import get_logger
from utils.custom_exception import CustomException

logging=get_logger(__name__)

class AnimeRecomendationPipeline:
    def __init__(self,persist_dir="chroma_vdb"):
        try:
          logging.info("initialising recomendation")
          vector_builder=VectoreStoreBuilder(csv_path="",persist_dir=persist_dir)
          retriver=vector_builder.load_vectore_store().as_retriever()
          self.recommder=AnimeRecomender(retriver=retriver,model_name=MODEL,api_key=GROQ_API_KEY)
          logging.info("recomender initialized suscessfully")
        except Exception as e:
           logging.error(f"error during initilizing {e}")
           raise CustomException(f"error initializing pipeline {e}")
        
    def create_recomendation(self,query):
       try:
        logging.info(f"user ask a query : {query}")
        recomendation=self.recommder.get_recomendation(query)
        logging.info(f"recomendation generated {recomendation}")
        return recomendation
       except Exception as e:
           logging.error(f"error during recomendation {e}")
           raise CustomException(f"error in recomendation pipeline {e}")
