import os

ENTRY = "My grandmother told me, 'If you can't say it to their face, don't say it behind their back,' and twenty years later I still hear her voice every time I'm tempted."

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
