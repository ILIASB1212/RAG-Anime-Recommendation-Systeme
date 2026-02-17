from src.data_loader import AnimeDataLoader
from src.vectore_store import VectoreStoreBuilder
from config.config import GROQ_API_KEY,MODEL
from utils.logger import get_logger
from utils.custom_exception import CustomException
from dotenv import load_dotenv

load_dotenv()

logging=get_logger(__name__)


def main():
    try:
        logging.info("start building pipeline")
        loader=AnimeDataLoader(original_csv="data/anime_with_synopsis.csv",proccesed_csv="data/anime_proseced.csv")
        processed_csv=loader.load_and_prosess()
        logging.info("data loaded and processed")
        vector_builder=VectoreStoreBuilder(processed_csv)
        vector_builder.build_and_save_vectore_store()
        logging.info("vectore store built perfectly")
        logging.info("pipeline built perfectly")
    except Exception as e:
           logging.error(f"error during building pipeline {e}")
           raise CustomException(f"error in building pipeline {e}")
    


if __name__=="__main__":
     main()
