from PIL import Image

# Параметри полотна (canvas size)
WIDTH = 960
HEIGHT = 540

INPUT_FILE = "DS5.txt"
OUTPUT_FILE = "result_DS5.png"

# Кольори в форматі RGB
BACKGROUND_COLOR = (255, 255, 255)  # білий фон
POINT_COLOR = (0, 0, 0)             # чорний колір точок


def render_dataset(input_path: str, output_path: str) -> None:
    # Створюємо растрове полотно заданого розміру 960x540 пкс
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND_COLOR)
    drawn_points = 0

    with open(input_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split()
            if len(parts) < 2:
                continue

            x = int(parts[0])
            y = int(parts[1])

            # Переведення з декартової системи (0; 0 внизу ліворуч, Y вгору)
            # в екранні координати растрового зображення (0; 0 вгорі ліворуч, Y вниз)
            y_screen = HEIGHT - 1 - y

            # Перевірка належності точки межам полотна
            if 0 <= x < WIDTH and 0 <= y_screen < HEIGHT:
                image.putpixel((x, y_screen), POINT_COLOR)
                drawn_points += 1

    # Збереження результату у графічному форматі PNG
    image.save(output_path, format="PNG")
    print(f"Готово! Відображено точок: {drawn_points}. Зображення збережено у '{output_path}'.")


if __name__ == "__main__":
    render_dataset(INPUT_FILE, OUTPUT_FILE)