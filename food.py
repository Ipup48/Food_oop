from typing import List
from recipe import Recipe
class Food :
    def __init__(self,nameTH:Str,category:Str):
        self._nameTH = nameTH
        self._category = category
        self._recipeList: List[Recipe] = []
        
    def addRecipe(self,recipe:Recipe):
        self._recipeList.append(recipe)
        
    def display(self):
        print(f"ชื่ออาหาร : {self._nameTH}")
        print(f"หมวดหมู่ : {self._category}")
        print(f"ส่วนผสมทั้งหมด:")
        
        if not self._recipeList :
            print(" - ไม่มีข้อมูลส่วนผสม")
        else:
            for recipe in self._recipeList:
                print(f"- {recipe._recipeName}:{recipe._quantity}:{recipe._unitName}")
        