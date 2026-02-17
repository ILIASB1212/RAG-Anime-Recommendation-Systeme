import streamlit as st
from pipeline.pipeline import AnimeRecomendationPipeline
from dotenv import load_dotenv

load_dotenv()


st.set_page_config(page_title="Animee recommender")

@st.cache_resource

def initiate_pipeline():
    return AnimeRecomendationPipeline()


pipeliene=initiate_pipeline()

st.title("anime recomendation systeme")

querry=st.chat_input("enter your prefirenses")
if querry:
    with st.spinner("recomendation...."):
        responce=pipeliene.create_recomendation(querry)
        st.markdown(responce)