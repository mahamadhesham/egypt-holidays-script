import re
import json

# GitHub: This is part of the original source code for Egyptian holidays
# from which we need to extract localized names.
egypt_code = """
        self.add_christmas_day(tr("عيد الميلاد المجيد"))
        self.add_holiday_jan_25(tr("ثورة ٢٥ يناير وعيد الشرطة"))
        self.add_holiday_apr_25(tr("عيد تحرير سيناء"))
        self.add_easter_monday(tr("عيد شم النسيم"))
        name = tr("عيد الفطر المبارك")
"""

def start_extracting():
    # Regex tool to find all Arabic text enclosed in tr("...")
    pattern = r'tr\("(.*?)"\)'
    matches = re.findall(pattern, egypt_code)

    # Save organized JSON to separate language data from code
    # to show the mentor our automated localization approach.
    with open('ar_EG.json', 'w', encoding='utf-8') as f:
        json.dump(matches, f, ensure_ascii=False, indent=4)

    # Success output message
    print("Success! The extraction script is done.")
    print("Extraction results:", matches)

if __name__ == "__main__":
    start_extracting()
