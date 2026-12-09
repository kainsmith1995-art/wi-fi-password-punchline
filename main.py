from pathlib import Path

Path('/output/entry.txt').write_text("I changed my Wi-Fi password to 'incorrect'; now the router tells everyone, 'Your password is incorrect.'", encoding='utf-8')
