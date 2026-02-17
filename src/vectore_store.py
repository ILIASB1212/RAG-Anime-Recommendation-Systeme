from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv


load_dotenv()

class VectoreStoreBuilder:
    def __init__(self,csv_path:str,persist_dir:str="CHroma_vdb"):
        self.csv_path=csv_path
        self.persist_dir=persist_dir
        self.embedings=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")


    def build_and_save_vectore_store(self):
        data=CSVLoader(
            file_path=self.csv_path,
            encoding="utf-8",
        ).load()


        text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=600,
    chunk_overlap=100, 
    length_function=len, 
    )

        combined_text = " ".join(map(str, data)) 
        chunks = text_splitter.split_text(combined_text)

        db=Chroma.from_texts(chunks,self.embedings,persist_directory=self.persist_dir)
        db.persist()


    def load_vectore_store(self):
        return Chroma(persist_directory=self.persist_dir,embedding_function=self.embedings)

