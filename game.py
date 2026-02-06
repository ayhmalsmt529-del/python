import tkinter as tk
import random
import winsound  # لإضافة المؤثرات الصوتية

# إعداد النافذة
window = tk.Tk()
window.title("older⏳🔊")
window.geometry("800x550")

canvas = tk.Canvas(window, width=800, height=400, bg="lightblue")
canvas.pack()

info_label = tk.Label(window, text="", font=("Arial", 14))
info_label.pack(pady=5)

timer_label = tk.Label(window, text="", font=("Arial", 12), fg="red")
timer_label.pack()

check_button = tk.Button(window, text="✅", font=("Arial", 12), command=lambda: check_order())
check_button.pack(pady=10)

level = 1
max_level = 7
boxes = []
texts = []
drag_data = {"item": None, "x": 0, "y": 0}
time_left = 0
timer_id = None

# دوال الصوت
def play_success_sound():
    winsound.MessageBeep(winsound.MB_ICONASTERISK)

def play_fail_sound():
    winsound.MessageBeep(winsound.MB_ICONHAND)

def start_level():
    global boxes, texts, time_left, timer_id
    canvas.delete("all")
    boxes = []
    texts = []
    info_label.config(text=f"🧩 level {level}: older", fg="black")

    box_count = level + 2
    time_left = max(10, 20 - level * 2)
    update_timer()

    numbers = list(range(1, box_count + 1))
    random.shuffle(numbers)

    spacing = 800 // (box_count + 1)
    for i, num in enumerate(numbers):
        x = spacing * (i + 1) - 40
        box = canvas.create_rectangle(x, 150, x + 80, 210, fill="orange", tags=(f"box", f"num{num}"))
        text = canvas.create_text(x + 40, 180, text=str(num), font=("Arial", 12), tags=(f"text{num}"))
        boxes.append(box)
        texts.append(text)

    if timer_id:
        window.after_cancel(timer_id)
    countdown()

def update_timer():
    timer_label.config(text=f"⏱  {time_left} ")

def countdown():
    global time_left, timer_id
    if time_left > 0:
        time_left -= 1
        update_timer()
        timer_id = window.after(1000, countdown)
    else:
        check_order(timeout=True)

def on_start_drag(event):
    items = canvas.find_overlapping(event.x, event.y, event.x, event.y)
    for item in items:
        if "box" in canvas.gettags(item):
            drag_data["item"] = item
            drag_data["x"] = event.x
            drag_data["y"] = event.y
            break

def on_drag(event):
    if drag_data["item"]:
        dx = event.x - drag_data["x"]
        dy = event.y - drag_data["y"]
        canvas.move(drag_data["item"], dx, dy)

        # تحريك النص المرتبط
        tags = canvas.gettags(drag_data["item"])
        for tag in tags:
            if tag.startswith("num"):
                text_items = canvas.find_withtag(f"text{tag[3:]}")
                for text_item in text_items:
                    canvas.move(text_item, dx, dy)
        drag_data["x"] = event.x
        drag_data["y"] = event.y

def on_drop(event):
    drag_data["item"] = None

def check_order(timeout=False):
    global level
    box_positions = []

    for box in boxes:
        coords = canvas.coords(box)
        x_center = (coords[0] + coords[2]) / 2
        tags = canvas.gettags(box)
        for tag in tags:
            if tag.startswith("num"):
                num = int(tag[3:])
                box_positions.append((x_center, num))

    box_positions.sort(key=lambda item: item[0])
    ordered_numbers = [num for _, num in box_positions]

    if ordered_numbers == sorted(ordered_numbers):
        play_success_sound()
        info_label.config(text=f"✅ good {level + 1}", fg="green")
        level += 1
        if level > max_level:
            info_label.config(text="🏆 ", fg="blue")
            canvas.delete("all")
            timer_label.config(text="")
        else:
            window.after(1500, start_level)
    else:
        play_fail_sound()
        if timeout:
            info_label.config(text="⛔ the Time is over ", fg="red")
        else:
            info_label.config(text="❌ mistake", fg="red")
        window.after(2000, start_level)

canvas.bind("<ButtonPress-1>", on_start_drag)
canvas.bind("<B1-Motion>", on_drag)
canvas.bind("<ButtonRelease-1>", on_drop)

start_level()
window.mainloop()