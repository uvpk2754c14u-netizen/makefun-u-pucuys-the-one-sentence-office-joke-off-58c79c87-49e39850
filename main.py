import os

JOKE = "大家總說開會是為了找出解決問題的方法，但我每次開完會只多出了三個必須發信道歉對象。"

def write_entry(path='/output/entry.txt'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if len(JOKE) < 1 or len(JOKE) >= 200 or '\n' in JOKE or '\r' in JOKE:
        raise ValueError("Invalid joke length or format")
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(JOKE)

if __name__ == '__main__':
    write_entry()
