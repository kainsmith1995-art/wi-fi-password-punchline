from pathlib import Path

JOKE = "I changed my Wi-Fi password to 'incorrect'; now the router gives guests a hint and they still blame the router."
Path('/output/entry.txt').write_text(JOKE, encoding='utf-8')
