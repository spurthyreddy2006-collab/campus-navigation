import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from agent import NavigationAgent

agent = NavigationAgent("graph.json")

root = tk.Tk()
root.title("Campus Navigation")
root.geometry("600x500")
root.resizable(False, False)

bg_image = Image.open("map.png").resize((600, 500))
bg_photo = ImageTk.PhotoImage(bg_image)

canvas = tk.Canvas(root, width=600, height=500, highlightthickness=0)
canvas.pack(fill="both", expand=True)

canvas.bg_photo = bg_photo
canvas.create_image(0, 0, image=bg_photo, anchor="nw")

locations = list(agent.graph.keys())

# Start dropdown
start_combo = ttk.Combobox(root, values=locations, state="readonly", width=30)
start_combo.place(relx=0.5, rely=0.35, anchor="center")
start_combo.set("Select Start Location")

# End dropdown
end_combo = ttk.Combobox(root, values=locations, state="readonly", width=30)
end_combo.place(relx=0.5, rely=0.45, anchor="center")
end_combo.set("Select Destination")

# Output box (WHITE)
result_label = tk.Label(root,
                        text="",
                        bg="white",
                        fg="black",
                        font=("Arial", 10),
                        width=35,
                        height=4,
                        relief="solid",
                        bd=1,
                        justify="center")
result_label.place(relx=0.5, rely=0.75, anchor="center")

def find_path():
    start = start_combo.get()
    end = end_combo.get()

    if start not in locations or end not in locations:
        result_label.config(text="Please select valid locations")
        return

    cost, path = agent.find_route(start, end)
    result_label.config(text=" → ".join(path) + f"\nDistance: {cost}")

# Button (FIXED)
btn = tk.Button(root, text="Find Route",
                command=find_path,
                bg="#ff4da6", fg="white",
                font=("Helvetica", 11, "bold"),
                relief="flat")
btn.place(relx=0.5, rely=0.55, anchor="center", width=140, height=35)

root.mainloop()