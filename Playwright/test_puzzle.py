import random


def generate_puzzle():
    """1-9 arası sayıları rastgele karıştırıp 3x3'lük bir bulmaca oluşturur"""
    numbers = list(range(1, 10))
    random.shuffle(numbers)

    # 3'erli gruplara ayırarak 3x3 matris oluştur
    puzzle = [numbers[i:i + 3] for i in range(0, 9, 3)]
    return puzzle


def print_puzzle(puzzle):
    """Bulmacayı güzel bir şekilde ekrana yazdırır"""
    for row in puzzle:
        print(" | ".join(f"{num:2}" for num in row))
    print()


def is_solved(puzzle):
    """Bulmacanın çözülüp çözülmediğini kontrol eder"""
    # Doğru sıralama: 1 2 3 4 5 6 7 8 9
    correct_order = list(range(1, 10))

    # Matrisi tek boyutlu hale getirip karşılaştır
    flat = [num for row in puzzle for num in row]
    return flat == correct_order


def get_new_position(row, col, direction):
    """Verilen yöne göre yeni satır-sütun koordinatlarını hesaplar"""
    if direction == "up" and row > 0:
        return row - 1, col
    if direction == "down" and row < 2:
        return row + 1, col
    if direction == "left" and col > 0:
        return row, col - 1
    if direction == "right" and col < 2:
        return row, col + 1
    return None  # Geçersiz hareket


def main():
    print("3x3 Sayı Bulmacası (8-puzzle benzeri)")
    print("Hedef: sayıları 1'den 9'a sıralı hale getirmek\n")

    puzzle = generate_puzzle()

    while True:
        print_puzzle(puzzle)

        if is_solved(puzzle):
            print("🎉 TEBRİKLER! Bulmacayı çözdünüz! 🎉")
            break

        move = input("Hareket (satır sütun yön) veya çıkmak için 'q': ").strip().lower()

        if move == 'q':
            print("Oyun kapatıldı.")
            break

        try:
            parts = move.split()
            if len(parts) != 3:
                print("Hatalı format! Örnek: 2 3 sağ")
                continue

            row = int(parts[0]) - 1  # 1 tabanlı → 0 tabanlı
            col = int(parts[1]) - 1
            direction = parts[2]

            if direction not in ["up", "down", "left", "right", "yukarı", "aşağı", "sol", "sağ"]:
                print("Geçersiz yön! (up/down/left/right veya yukarı/aşağı/sol/sağ)")
                continue

            # Türkçe yönleri de destekleyelim
            direction_map = {
                "yukarı": "up",
                "aşağı": "down",
                "sol": "left",
                "sağ": "right"
            }
            direction = direction_map.get(direction, direction)

            new_pos = get_new_position(row, col, direction)
            if new_pos is None:
                print("Bu yönde hareket mümkün değil!")
                continue

            new_row, new_col = new_pos

            # Sayıları yer değiştir
            puzzle[row][col], puzzle[new_row][new_col] = puzzle[new_row][new_col], puzzle[row][col]

        except ValueError:
            print("Hatalı giriş! Satır ve sütun sayısal olmalı.")
        except Exception as e:
            print(f"Hata oluştu: {e}")


if __name__ == "__main__":
    main()