import ast
import pandas as pd
from src.models.person import Person
from typing import List

def load_participants(file_path:str) -> List[Person]:
    df = pd.read_csv(file_path, encoding="utf-8")
    return [
        Person(
            name=row["name"],
            telephone=str(row["telephone"]),  # Ensure it's a string
            wishlist=ast.literal_eval(row["wishlist"])
        ) for index, row in df.iterrows()]

if __name__ == "__main__":
    print(load_participants("participants.csv"))