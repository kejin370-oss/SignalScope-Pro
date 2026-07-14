import json
from tkinter import Tk
from tkinter.filedialog import asksaveasfilename, askopenfilename


class SaveManager:

    def save(self, walls, routers):

        root = Tk()
        root.withdraw()

        filename = asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON Files", "*.json")],
            title="Save SignalScope Project"
        )

        root.destroy()

        if not filename:
            return

        data = {
            "walls": walls,
            "routers": routers
        }

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    def load(self):

        root = Tk()
        root.withdraw()

        filename = askopenfilename(
            filetypes=[("JSON Files", "*.json")],
            title="Open SignalScope Project"
        )

        root.destroy()

        if not filename:
            return None, None

        with open(filename, "r") as file:
            data = json.load(file)

        walls = [tuple(w) for w in data["walls"]]
        routers = [tuple(r) for r in data["routers"]]

        return walls, routers