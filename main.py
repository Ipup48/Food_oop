from recipe import Recipe
from food import Food 

if __name__ == "__main__":
    # ==========================================
    # 1. นิยามรายชื่อเมนูอาหารทั้งหมด (1 - 100)
    # ==========================================
    rice_menus = [
        "ข้าวกะเพราไก่", "ข้าวกะเพราหมู", "ข้าวกะเพราหมูกรอบ", "ข้าวกะเพราทะเล", "ข้าวกะเพราเนื้อ",
        "ข้าวกะเพราไข่เยี่ยวม้า", "ข้าวผัดหมู", "ข้าวผัดไก่", "ข้าวผัดกุ้ง", "ข้าวผัดปู",
        "ข้าวผัดทะเล", "ข้าวผัดพริกแกงหมู", "ข้าวผัดพริกแกงไก่", "ข้าวผัดพริกแกงทะเล", "ข้าวผัดน้ำพริกเผา",
        "ข้าวผัดต้มยำ", "ข้าวผัดอเมริกัน", "ข้าวหมูกระเทียม", "ข้าวไก่กระเทียม", "ข้าวกุ้งกระเทียม",
        "ข้าวหมูทอดน้ำปลา", "ข้าวหมูทอดไข่ดาว", "ข้าวหมูผัดพริกไทยดำ", "ข้าวไก่ผัดพริกไทยดำ", "ข้าวหมูผัดขิง",
        "ข้าวไก่ผัดขิง", "ข้าวหมูผัดพริกหยวก", "ข้าวไก่ผัดเม็ดมะม่วง", "ข้าวหมูผัดเปรี้ยวหวาน", "ข้าวไก่ผัดเปรี้ยวหวาน",
        "ข้าวผัดคะน้าหมูกรอบ", "ข้าวหมูแดง", "ข้าวหมูกรอบ", "ข้าวขาหมู", "ข้าวมันไก่",
        "ข้าวมันไก่ทอด", "ข้าวไข่เจียวหมูสับ", "ข้าวไข่เจียวกุ้ง", "ข้าวไข่เจียวแหนม", "ข้าวไข่ข้นกุ้ง",
        "ข้าวไข่ข้นหมู", "ข้าวไข่ข้นแฮมชีส", "ข้าวราดแกงเขียวหวานไก่", "ข้าวราดพะแนงหมู", "ข้าวราดมัสมั่นเนื้อ",
        "ข้าวราดแกงเผ็ดเป็ดย่าง", "ข้าวราดแกงป่าไก่", "ข้าวราดผัดฉ่าทะเล", "ข้าวราดผัดเผ็ดหมูป่า", "ข้าวปลาหมึกผัดไข่เค็ม"
    ]

    noodle_menus = [
        "ผัดไทย", "ผัดไทยกุ้งสด", "ผัดซีอิ๊วหมู", "ผัดซีอิ๊วไก่", "ผัดซีอิ๊วทะเล",
        "ราดหน้าหมู", "ราดหน้าไก่", "ราดหน้าทะเล", "ก๋วยเตี๋ยวคั่วไก่", "ก๋วยเตี๋ยวคั่วทะเล",
        "มาม่าผัดขี้เมา", "มาม่าผัดต้มยำ", "สุกี้แห้งหมู", "สุกี้แห้งทะเล", "สุกิ้น้ำหมู",
        "สุกิ้น้ำไก่", "เส้นใหญ่ผัดซีอิ๊ว", "เส้นหมี่ผัดซีอิ๊ว", "เส้นหมี่ผัดกระเฉด", "ผัดหมี่ซั่ว",
        "วุ้นเส้นผัดไข่", "ตำเส้นเล็ก", "ตำซั่ว", "ยำขนมจีน", "ยำวุ้นเส้น", "ยำมาม่า"
    ]

    soup_and_other_menus = [
        "ต้มยำกุ้ง", "ต้มยำรวมมิตร", "ต้มแซ่บกระดูกอ่อน", "ต้มจืดเต้าหู้หมูสับ", "ต้มจืดวุ้นเส้น",
        "แกงจืดตำลึงหมูสับ", "แกงเขียวหวานไก่", "แกงพะแนงหมู", "แกงมัสมั่นเนื้อ", "แกงส้มชะอมไข่",
        "แกงส้มแป๊ะซะ", "แกงป่าหมู", "แกงเลียงกุ้งสด", "แกงเผ็ดหมู", "แกงคั่วหอยขม",
        "แกงไตปลา", "ไข่ตุ๋น", "ไข่พะโล้", "คอหมูย่างน้ำจิ้มแจ่ว", "ไก่ทอดเกลือ",
        "หมูสามชั้นทอดน้ำปลา", "หมูกรอบผัดพริกเกลือ", "หมูสับผัดไข่เค็ม", "กุ้งผัดผงกะหรี่"
    ]

    all_food_objects = []

    # 2. สร้าง Object คลาส Food ตามแต่ละหมวดหมู่
    for menu_name in rice_menus:
        all_food_objects.append(Food(nameTH=menu_name, category="เมนูข้าว / จานเดียว"))

    for menu_name in noodle_menus:
        all_food_objects.append(Food(nameTH=menu_name, category="เมนูเส้น"))

    for menu_name in soup_and_other_menus:
        all_food_objects.append(Food(nameTH=menu_name, category="ต้ม แกง และอื่นๆ"))

    # ==========================================
    # 3. ใส่ข้อมูลสูตรอาหาร (แก้ไขเป็น recipe_name เรียบร้อยแล้ว)
    # ==========================================
    
    # ผูกสูตรกับเมนูที่ 98: หมูกรอบผัดพริกเกลือ (Index 97)
    menu_prik_kleur = all_food_objects[97]
    menu_prik_kleur.addRecipe(Recipe(recipe_name="รากผักชีสับละเอียด", quantity=5.0, unitName="ราก"))
    menu_prik_kleur.addRecipe(Recipe(recipe_name="กระเทียมสับ", quantity=5.0, unitName="กลีบ"))
    menu_prik_kleur.addRecipe(Recipe(recipe_name="พริกขี้หนูสับหยาบ", quantity=10.0, unitName="เม็ด"))
    menu_prik_kleur.addRecipe(Recipe(recipe_name="เกลือ", quantity=0.5, unitName="ช้อนชา"))
    menu_prik_kleur.addRecipe(Recipe(recipe_name="ผงปรุงรส", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_prik_kleur.addRecipe(Recipe(recipe_name="ผักชีซอย", quantity=1.0, unitName="ต้น"))

    # ผูกสูตรกับเมนูที่ 2: ข้าวกะเพราหมู (Index 1)
    menu_kaprao = all_food_objects[1]
    menu_kaprao.addRecipe(Recipe(recipe_name="พริกสด", quantity=6.0, unitName="เม็ด"))
    menu_kaprao.addRecipe(Recipe(recipe_name="กระเทียมกลีบเล็ก", quantity=2.0, unitName="ช้อนโต๊ะ"))
    menu_kaprao.addRecipe(Recipe(recipe_name="น้ำมันพืช", quantity=2.0, unitName="ช้อนโต๊ะ"))
    menu_kaprao.addRecipe(Recipe(recipe_name="พริกไทยป่น", quantity=1.0, unitName="ช้อนชา"))
    menu_kaprao.addRecipe(Recipe(recipe_name="ผงปรุงรส", quantity=0.5, unitName="ช้อนชา"))
    menu_kaprao.addRecipe(Recipe(recipe_name="น้ำตาลทราย", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_kaprao.addRecipe(Recipe(recipe_name="ซอสหอยนางรม", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_kaprao.addRecipe(Recipe(recipe_name="ซอสปรุงรส", quantity=0.5, unitName="ช้อนโต๊ะ"))
    menu_kaprao.addRecipe(Recipe(recipe_name="ใบกะเพรา", quantity=1.0, unitName="ตามชอบ"))

    # ผูกสูตรกับเมนูที่ 18: ข้าวหมูกระเทียม (Index 17)
    menu_garlic = all_food_objects[17]
    menu_garlic.addRecipe(Recipe(recipe_name="กระเทียม", quantity=0.5, unitName="ถ้วยตวง"))
    menu_garlic.addRecipe(Recipe(recipe_name="น้ำมันหอย", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_garlic.addRecipe(Recipe(recipe_name="ซีอิ๊วขาว", quantity=2.0, unitName="ช้อนโต๊ะ"))
    menu_garlic.addRecipe(Recipe(recipe_name="น้ำตาล", quantity=1.0, unitName="ช้อนชา"))
    menu_garlic.addRecipe(Recipe(recipe_name="น้ำมัน", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_garlic.addRecipe(Recipe(recipe_name="พริกไทย", quantity=1.0, unitName="โรยหน้า"))
    menu_garlic.addRecipe(Recipe(recipe_name="ผักชี", quantity=1.0, unitName="สำหรับแต่งหน้า"))

    # ผูกสูตรกับเมนูที่ 61: มาม่าผัดขี้เมา (Index 60)
    menu_keemao = all_food_objects[60]
    menu_keemao.addRecipe(Recipe(recipe_name="พริกไทยสด", quantity=2.5, unitName="พวง"))
    menu_keemao.addRecipe(Recipe(recipe_name="พริกชี้ฟ้าแดง", quantity=4.0, unitName="เม็ด"))
    menu_keemao.addRecipe(Recipe(recipe_name="กระเทียมสับ", quantity=4.0, unitName="กลีบ"))
    menu_keemao.addRecipe(Recipe(recipe_name="ข้าวโพดอ่อน", quantity=5.0, unitName="ฝัก"))
    menu_keemao.addRecipe(Recipe(recipe_name="ใบมะกรูด", quantity=5.0, unitName="ใบ"))
    menu_keemao.addRecipe(Recipe(recipe_name="ใบกะเพรา", quantity=1.0, unitName="กำ"))
    menu_keemao.addRecipe(Recipe(recipe_name="น้ำตาลทราย", quantity=0.5, unitName="ช้อนโต๊ะ"))
    menu_keemao.addRecipe(Recipe(recipe_name="น้ำมันหอย", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_keemao.addRecipe(Recipe(recipe_name="น้ำเปล่า", quantity=0.5, unitName="ช้อนโต๊ะ"))
    menu_keemao.addRecipe(Recipe(recipe_name="น้ำมันพืช", quantity=1.0, unitName="ช้อนโต๊ะ"))

    # ผูกสูตรกับเมนูที่ 100: กุ้งผัดผงกะหรี่ (Index 99)
    menu_karee = all_food_objects[99]
    menu_karee.addRecipe(Recipe(recipe_name="ผงกะหรี่", quantity=2.0, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="น้ำพริกเผา", quantity=1.5, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="กระเทียมสับ", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="ซอสปรุงรส", quantity=0.5, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="น้ำตาลทราย", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="ซีอิ๊วขาว", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="ซอสเห็ดหอม", quantity=3.0, unitName="ช้อนโต๊ะ"))
    menu_karee.addRecipe(Recipe(recipe_name="นมข้นจืด", quantity=0.33, unitName="ถ้วยตวง"))
    menu_karee.addRecipe(Recipe(recipe_name="น้ำเปล่า", quantity=0.25, unitName="ถ้วยตวง"))
    menu_karee.addRecipe(Recipe(recipe_name="น้ำมันพืช", quantity=1.0, unitName="ช้อนโต๊ะ"))

    # ผูกสูตรกับเมนูที่ 12: ข้าวผัดพริกแกงหมู (Index 11)
    menu_prik_gaeng = all_food_objects[11]
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="ถั่วฝักยาวหั่น", quantity=1.0, unitName="ถ้วย"))
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="น้ำมันพืช", quantity=2.0, unitName="ช้อนโต๊ะ"))
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="น้ำพริกแกงเผ็ด", quantity=1.5, unitName="ช้อนโต๊ะ"))
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="น้ำปลา", quantity=1.0, unitName="ช้อนโต๊ะ"))
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="น้ำตาลทราย", quantity=0.5, unitName="ช้อนโต๊ะ"))
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="ใบมะกรูดซอย", quantity=3.0, unitName="ใบ"))
    menu_prik_gaeng.addRecipe(Recipe(recipe_name="พริกชี้ฟ้าแดง", quantity=1.0, unitName="ตกแต่ง"))

    # ==========================================
    # 4. ลูปเพื่อสั่งแสดงผลเมนูอาหารทั้งหมด (1 - 100)
    # ==========================================
    print(f"=== ระบบฐานข้อมูลเมนูอาหารสำเร็จรูป (รวมทั้งสิ้น {len(all_food_objects)} เมนู) ===")
    print("=" * 60)
    
    for idx, food in enumerate(all_food_objects, 1):
        print(f"ลำดับเมนูอาหารที่ {idx}")
        food.display()
        print("-" * 40)