import cv2
import os
import math

# --- НАСТРОЙКИ ---
SIZES = [2000, 1200, 800]
BALL_PERCENT = 0.80  # Шар займет 80% размера итогового фото
EXTENSIONS = ('.jpg', '.jpeg', '.png', '.webp')
OUTPUT_DIR = 'done_final'

# --- ПЕРЕМЕННЫЕ ---
current_center = (0, 0)  # (x, y) в координатах экрана
current_radius = 0  # в пикселях экрана
drawing = False
start_point = (0, 0)


def process_photos():
    global current_center, current_radius, drawing, start_point

    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)

    files = [f for f in os.listdir('.') if f.lower().endswith(EXTENSIONS)]
    print(f"Найдено {len(files)} фото.")
    print("-------------------------------------------------")
    print("МЫШЬ:      Левая кнопка + Тянуть -> Нарисовать круг")
    print("КЛАВИШИ:   СТРЕЛКИ -> Двигать круг")
    print("           W / S   -> Менять размер")
    print("           SPACE   -> Сохранить")
    print("           ESC     -> Выход")
    print("-------------------------------------------------")

    # Используем AUTOSIZE, чтобы окно само подстроилось под картинку (без сжатия)
    cv2.namedWindow("CROP STUDIO", cv2.WINDOW_AUTOSIZE)

    # Обработчик мыши
    def mouse_handler(event, x, y, flags, param):
        global drawing, start_point, current_center, current_radius

        if event == cv2.EVENT_LBUTTONDOWN:
            drawing = True
            start_point = (x, y)
            current_center = (x, y)
            current_radius = 0

        elif event == cv2.EVENT_MOUSEMOVE:
            if drawing:
                # Считаем радиус от центра
                dx = x - start_point[0]
                dy = y - start_point[1]
                current_radius = int(math.sqrt(dx * dx + dy * dy))

        elif event == cv2.EVENT_LBUTTONUP:
            drawing = False
            # Фиксация
            dx = x - start_point[0]
            dy = y - start_point[1]
            current_radius = int(math.sqrt(dx * dx + dy * dy))

    cv2.setMouseCallback("CROP STUDIO", mouse_handler)

    for filename in files:
        img = cv2.imread(filename)
        if img is None: continue

        real_h, real_w = img.shape[:2]

        # 1. Правильное масштабирование для экрана (без искажений!)
        # Ограничиваем высоту до 800px, чтобы влезло на любой экран
        target_h = 800
        if real_h > target_h:
            scale = target_h / real_h
            display_w = int(real_w * scale)
            display_h = target_h
        else:
            scale = 1.0
            display_w = real_w
            display_h = real_h

        # Ресайзим копию для показа
        img_display = cv2.resize(img, (display_w, display_h), interpolation=cv2.INTER_AREA)

        # Сброс параметров для нового фото
        current_center = (display_w // 2, display_h // 2)  # Ставим в центр по дефолту
        current_radius = int(display_h * 0.3)  # Дефолтный радиус
        drawing = False

        while True:
            # Рисуем интерфейс на копии
            canvas = img_display.copy()

            cx, cy = current_center
            r = current_radius

            # --- ВИЗУАЛИЗАЦИЯ ---
            if r > 0:
                # 1. Желтый круг (границы шара)
                cv2.circle(canvas, (cx, cy), r, (0, 255, 255), 2)
                cv2.circle(canvas, (cx, cy), 3, (0, 0, 255), -1)  # Центр

                # 2. Зеленая рамка (будущий кроп)
                # Логика: Шар (2*r) должен быть 80% (BALL_PERCENT) от стороны квадрата
                # Square_Side = (2 * r) / 0.8
                crop_side_display = int((r * 2) / BALL_PERCENT)
                half_side = crop_side_display // 2

                l = cx - half_side
                t = cy - half_side
                R_box = cx + half_side
                B_box = cy + half_side

                # Рисуем рамку
                cv2.rectangle(canvas, (l, t), (R_box, B_box), (0, 255, 0), 2)

                # Затемняем фон вокруг, чтобы выделить кроп
                # (Простой способ: нарисовать полупрозрачные черные прямоугольники)
                overlay = canvas.copy()
                # Верх, Низ, Лево, Право (вокруг рамки)
                cv2.rectangle(overlay, (0, 0), (display_w, t), (0, 0, 0), -1)  # Top
                cv2.rectangle(overlay, (0, B_box), (display_w, display_h), (0, 0, 0), -1)  # Bottom
                cv2.rectangle(overlay, (0, t), (l, B_box), (0, 0, 0), -1)  # Left
                cv2.rectangle(overlay, (R_box, t), (display_w, B_box), (0, 0, 0), -1)  # Right

                cv2.addWeighted(overlay, 0.6, canvas, 0.4, 0, canvas)

            # Инфо
            cv2.putText(canvas, f"File: {filename}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(canvas, "ARROWS: Move | W/S: Size | SPACE: Save", (10, display_h - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

            cv2.imshow("CROP STUDIO", canvas)

            # --- УПРАВЛЕНИЕ ---
            k = cv2.waitKey(20)

            if k == 27:  # ESC
                cv2.destroyAllWindows()
                return

            elif k == 32:  # SPACE -> Сохранить
                break

            # Стрелки (коды могут отличаться, добавил дубли W/A/S/D)
            elif k == 82 or k == ord('w'):  # Вверх (или W для размера)
                # Конфликт W, пусть W меняет размер, а стрелка двигает
                pass

                # Реализуем движение (Стрелки)
            # Коды стрелок в OpenCV (Windows): 2490368 (Up), 2621440 (Down)...
            # Проще использовать ord() для букв и стандартные коды

            if k == 0 or k == 2490368:  # Up (иногда 0)
                current_center = (cx, cy - 2)
            elif k == 1 or k == 2621440:  # Down
                current_center = (cx, cy + 2)
            elif k == 2 or k == 2424832:  # Left
                current_center = (cx - 2, cy)
            elif k == 3 or k == 2555904:  # Right
                current_center = (cx + 2, cy)

            # W / S для размера (или + / -)
            elif k == ord('w') or k == ord('+') or k == ord('='):
                current_radius += 2
            elif k == ord('s') or k == ord('-') or k == ord('_'):
                current_radius = max(5, current_radius - 2)

            # Дублируем стрелки на I/K/J/L для надежности
            elif k == ord('i'):
                current_center = (cx, cy - 5)
            elif k == ord('k'):
                current_center = (cx, cy + 5)
            elif k == ord('j'):
                current_center = (cx - 5, cy)
            elif k == ord('l'):
                current_center = (cx + 5, cy)

        # --- СОХРАНЕНИЕ ---
        # Переводим экранные координаты в реальные
        real_cx = int(current_center[0] / scale)
        real_cy = int(current_center[1] / scale)
        real_r = int(current_radius / scale)

        # Размер кропа (чтобы шар был 80%)
        real_crop_size = int((real_r * 2) / BALL_PERCENT)
        half_crop = real_crop_size // 2

        l = real_cx - half_crop
        t = real_cy - half_crop
        r = real_cx + half_crop
        b = real_cy + half_crop

        # Вырезаем с умным заполнением краев (Reflection)
        x1 = max(0, l);
        y1 = max(0, t)
        x2 = min(real_w, r);
        y2 = min(real_h, b)

        chunk = img[y1:y2, x1:x2]

        top_pad = max(0, -t)
        bottom_pad = max(0, b - real_h)
        left_pad = max(0, -l)
        right_pad = max(0, r - real_w)

        if top_pad > 0 or bottom_pad > 0 or left_pad > 0 or right_pad > 0:
            try:
                final_crop = cv2.copyMakeBorder(chunk, top_pad, bottom_pad, left_pad, right_pad, cv2.BORDER_REFLECT_101)
            except:
                final_crop = cv2.copyMakeBorder(chunk, top_pad, bottom_pad, left_pad, right_pad, cv2.BORDER_REPLICATE)
        else:
            final_crop = chunk

        print(f"Сохраняю {filename}...")
        name, ext = os.path.splitext(filename)
        for size in SIZES:
            res = cv2.resize(final_crop, (size, size), interpolation=cv2.INTER_LANCZOS4)
            cv2.imwrite(f"{OUTPUT_DIR}/{name}_{size}{ext}", res)

    cv2.destroyAllWindows()
    print("Готово!")


if __name__ == "__main__":
    process_photos()
