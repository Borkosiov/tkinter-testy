import tkinter as tk
import unittest
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Suma")

        self.entry_a = tk.Entry(self)
        self.entry_a.pack()

        self.entry_b = tk.Entry(self)
        self.entry_b.pack()

        self.btn = tk.Button(self, text="Oblicz", command=self.suma)
        self.btn.pack()

        self.result_label = tk.Label(self, text="Wynik:")
        self.result_label.pack()

    def suma(self):
        try:
            a = float(self.entry_a.get())
            b = float(self.entry_b.get())
            self.result_label.config(text=str(a + b))
        except ValueError:
            self.result_label.config(text="Błąd danych")


class TestApp(unittest.TestCase):

    def setUp(self):
        self.app = App()
        self.app.withdraw()

    def tearDown(self):
        self.app.destroy()

    def test_suma(self):
        self.app.entry_a.insert(0, "5")
        self.app.entry_b.insert(0, "10")
        self.app.btn.invoke()

        result = self.app.result_label.cget("text")
        self.assertEqual(result, "15.0")

    def test_input(self):
        self.app.entry_a.insert(0, "abc")
        self.app.entry_b.insert(0, "5")
        self.app.btn.invoke()

        result = self.app.result_label.cget("text")
        self.assertEqual(result, "Błąd danych")

    def test_empty(self):
        self.app.btn.invoke()

        result = self.app.result_label.cget("text")
        self.assertEqual(result, "Błąd danych")


if __name__ == "__main__":
    app = App()
    app.mainloop()
    unittest.main()
    
