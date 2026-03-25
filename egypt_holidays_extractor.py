import re
import json

# ده جزء من كود ملف مصر اللي إنت جبته من GitHub
egypt_code = """
    self._add_christmas_day(tr("عيد الميلاد المجيد"))
    self._add_holiday_jan_25(tr("ثورة ٢٥ يناير وعيد الشرطة"))
    self._add_holiday_apr_25(tr("عيد تحرير سيناء"))
    self._add_easter_monday(tr("عيد شم النسيم"))
    name = tr("عيد الفطر المبارك")
"""

def start_extracting():
    # دي الأداة اللي بتصطاد الكلام العربي من وسط الكود
    pattern = r'tr\("(.+?)"\)'
    matches = re.findall(pattern, egypt_code)
    
    # تحويل اللي اصطدناه لملف JSON منظم
    # عشان نوري المينتور إننا نقدر نفصل اللغة عن الكود
    with open('ar_EG.json', 'w', encoding='utf-8') as f:
        json.dump(matches, f, ensure_ascii=False, indent=4)
    
    print("✅ ممتاز يا محمد! السكريبت اشتغل.")
    print("نتائج الاستخراج:", matches)

if __name__ == "__main__":
    start_extracting()