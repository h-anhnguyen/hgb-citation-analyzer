import re
from collections import defaultdict,Counter










with open("sample_hgb_text.txt","r",encoding="utf-8") as file:
 text = file.read()
pattern = r"(§\s*(?:(?:\d+|[I|V|X]+|ff\.|Abs\.\s*\d+|Nr\.\s*\d+|[a-z])(?:\s*,\s*|\s+)?)+)\s+(HGB|GmbHG|AktG|BGB)"

law_group = defaultdict(list)

for match in re.finditer(pattern,text,re.IGNORECASE):
    law_codes = match.group(2).strip()
    paragraph =  match.group(1).upper().strip()

    law_group[law_codes].append(paragraph)


def sort_by_number(item):
    
    match = re.search(r'\d+', item[0])
    if match:
        return int(match.group())
    return 0

for law_codes, references in law_group.items():
    print(f"Title:{law_codes}")
    counts = Counter(references)
    for ref, count in sorted(counts.items(),key=sort_by_number):
        print(f"{ref}-{law_codes}:({count}times)") 
    print()


