import pandas as pd

class AnimeDataLoader:
    def __init__(self,original_csv:str,proccesed_csv:str):
        self.original_csv=original_csv
        self.proccesed_csv=proccesed_csv
    
    def load_and_prosess(self):
        df = pd.read_csv(self.original_csv, encoding="utf-8", on_bad_lines='skip').dropna()
        required_cols={"Name","Genres","sypnopsis"}
        missing=required_cols-set(df.columns)
        if missing:
            raise ValueError("missing columns in csv")
        
        df["combined_infos"]=(
            "Title : " + df["Name"] +"... Overview : " + df["sypnopsis"] + "Genre : " + df["Genres"]
        )

        df[["combined_infos"]].to_csv(self.proccesed_csv,index=False,encoding="utf-8")

        return self.proccesed_csv