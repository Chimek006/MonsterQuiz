import tkinter as tk
from tkinter import messagebox
from typing import Dict, Any, List, Set

FULL_MONSTERS = [
    "Basic", "Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Violet", "Ultra Rosa",
    "Juiced Monarch", "The Doctor", "VR46", "Full Throttle", "Ultra Red",
    "Juiced Khaotic", "Ultra Blue", "Ultra Black", "Ultra", "Aussie Lemonade Juiced",
    "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Ultra Gold", "Ultra Paradise",
    "Nitro Super Dry", "Bad Apple", "Ultra Vice (Guava)", "Viking Berry Juice",
    "Rehab Wild Berry Tea", "Killer Brew Loca Moca", "Peach Dragon Ice Tea", "Absolutely Zero", 
    "Java Cafe Latte", "Java Irish Creme", "Java Salted Caramel"
]

DRZEWO = {
    "question": "Wolisz iść do sklepu stacjonarnego, czy zamawiać Monster online?",
    "answers": {
        "Stacjonarnie": 
        {
            "filter": 
            ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Violet", "Ultra Rosa",
                       "Full Throttle", "Ultra Red", "Juiced Khaotic", "Ultra Blue", "Ultra Black",
                       "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Ultra Gold", "Ultra Paradise",
                       "Nitro Super Dry", "Bad Apple", "Ultra", "Aussie Lemonade Juiced", "Basic", "Ultra Violet", "Ultra Rosa",
                       "Juiced Monarch", "The Doctor", "VR46"],

            "question": "Kupujesz Monstery w Żabce, czy wolisz inną sieciówkę?",

            "answers": 
            {
                "Żabka": 
                {
                    "filter": 
                    ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Violet", "Ultra Rosa",
                       "Full Throttle", "Ultra Red", "Juiced Khaotic", "Ultra Blue", "Ultra Black",
                       "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Ultra Gold", "Ultra Paradise",
                       "Nitro Super Dry", "Bad Apple", "Ultra", "Aussie Lemonade Juiced", "Basic",
                       "Juiced Monarch", "The Doctor", "VR46"],

                    "question": "Czy zależy Ci na wersji bez cukru / niskokalorycznej?",

                    "answers": 
                    {
                        "tak":
                        {
                           "filter": 
                            ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Violet", "Ultra Rosa",
                                "Full Throttle", "Ultra Red", "Ultra Blue", "Ultra Black", "Ultra Gold", "Ultra Paradise",
                                "Nitro Super Dry", "Ultra"],

                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Red"]},
                               "Umiarkowany":{"filter": ["Ultra Violet", "Ultra Rosa", "Full Throttle", "Ultra Blue", "Ultra Black", "Ultra Gold", "Ultra Paradise", "Nitro Super Dry", "Ultra"]},
                               "Kwaśny":{"filter": ["Niestety, żaden z całej serii monster nie będzie Ci odpowiadać, przykro nam"]}     #No monster
                           } 
                        },
                        "nie":
                        {
                           "filter":["Juiced Khaotic", "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", 
                                     "Bad Apple", "Aussie Lemonade Juiced", "Basic", "Juiced Monarch", "The Doctor", "VR46"],

                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Juiced Khaotic", "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Basic", "Juiced Monarch",]},
                               "Umiarkowany":{"filter": ["The Doctor", "VR46"]},
                               "Kwaśny":{"filter": ["Bad Apple", "Aussie Lemonade Juiced"]}
                           } 
                        }
                    }
                },

                "inne": 
                {
                    "filter": ["Bad Apple", "Mango Loco Juiced", "Pipeline Punch", "Pacific Punch", "Ultra Violet", "Ultra Rosa",
                                "Full Throttle", "Ultra Black", "Ultra Gold", "Ultra", "Juiced Khaotic", "Juiced Monarch", "The Doctor",
                                "Ultra Peachy Keen", "Basic", "Ultra Fiesta Mango"],
                    "question": "Czy zależy Ci na wersji bez cukru / niskokalorycznej?",
                    "answers": 
                    {
                        "tak":
                        {
                           "filter":["Ultra Peachy Keen", "Ultra Violet", "Ultra Rosa", "Ultra Fiesta Mango","Full Throttle", 
                                     "Ultra Black", "Ultra Gold", "Ultra"],
                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Ultra Peachy Keen", "Ultra Fiesta Mango"]},
                               "Umiarkowany":{"filter": ["Ultra Violet", "Ultra Rosa", "Full Throttle", "Ultra Black", "Ultra Gold", "Ultra"]},
                               "Kwaśny":{"filter": ["Niestety, żaden z całej serii monster nie będzie Ci odpowiadać, przykro nam"]}     #No monster
                           } 
                        },
                        "nie":
                        {
                           "filter":["Bad Apple", "Juiced Khaotic", "Juiced Monarch", "The Doctor", "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Basic"],
                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Juiced Khaotic", "Juiced Monarch", "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Basic"]},
                               "Umiarkowany":{"filter": ["The Doctor"]},    #Done
                               "Kwaśny":{"filter": ["Bad Apple"]}           #Done
                           } 
                        }
                    }
                }
            }
        },

        "Online": 
        {
            "question": "Czy masz wysoki budżet i chcesz kupować limitowane / importowane smaki?",
            "answers": 
            {
                "tak": 
                {
                    "filter": ["Ultra Vice (Guava)", "Viking Berry Juice", "Rehab Wild Berry Tea", "Killer Brew Loca Moca", "Peach Dragon Ice Tea", 
                               "Absolute Zero", "Java Salted Caramel", "Java Caffe Latte", "Java Irish Creme"],
                    "question": "Czy zależy Ci na wersji bez cukru / niskokalorycznej?",
                    "answers": 
                    {
                        "tak":
                        {
                           "filter":["Ultra Vice (Guava)", "Peach Dragon Ice Tea", "Absolute Zero",],
                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Ultra Vice (Guava)"]},             #Done
                               "Umiarkowany":{"filter": ["Peach Dragon Ice Tea", "Absolute Zero"]},
                               "Kwaśny":{"filter": ["Niestety, żaden z całej serii monster nie będzie Ci odpowiadać, przykro nam"]}     #No monster
                           } 
                        },
                        "nie":
                        {
                           "filter": ["Viking Berry Juice", "Rehab Wild Berry Tea", "Killer Brew Loca Moca", 
                                "Java Salted Caramel", "Java Caffe Latte", "Java Irish Creme"],
                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Viking Berry Juice", "Killer Brew Loca Moca", 
                                "Java Salted Caramel", "Java Caffe Latte", "Java Irish Creme"]},
                               "Umiarkowany":{"filter": ["Rehab Wild Berry Tea"]},      #Done
                               "Kwaśny":{"filter": ["Niestety, żaden z całej serii monster nie będzie Ci odpowiadać, przykro nam"]}     #No monster
                           } 
                        }
                    }
                },
                "nie":
                {
                    "filter": 
                    ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Violet", "Ultra Rosa",
                       "Full Throttle", "Ultra Red", "Juiced Khaotic", "Ultra Blue", "Ultra Black",
                       "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Ultra Gold", "Ultra Paradise",
                       "Nitro Super Dry", "Bad Apple", "Ultra", "Aussie Lemonade Juiced", "Basic",
                       "Juiced Monarch", "The Doctor", "VR46"],
                    "question": "Czy zależy Ci na wersji bez cukru / niskokalorycznej?",
                    "answers": 
                    {
                        "tak":
                        {
                           "filter": 
                            ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Violet", "Ultra Rosa",
                                "Full Throttle", "Ultra Red", "Ultra Blue", "Ultra Black",
                                "Ultra Gold", "Ultra Paradise", "Nitro Super Dry", "Ultra"],

                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Ultra Peachy Keen", "Ultra Fiesta Mango", "Ultra Red"]},
                               "Umiarkowany":{"filter": ["Ultra Violet", "Ultra Rosa", "Full Throttle", "Ultra Blue", "Ultra Black", "Ultra Gold", "Ultra Paradise", "Nitro Super Dry", "Ultra"]},
                               "Kwaśny":{"filter": ["Niestety, żaden z całej serii monster nie będzie Ci odpowiadać, przykro nam"]}     #No monster
                           } 
                        },
                        "nie":
                        {
                           "filter":["Juiced Khaotic", "Pacific Punch", "Pipeline Punch", "Bad Apple", 
                                     "Aussie Lemonade Juiced", "Basic", "Juiced Monarch", "The Doctor", "VR46"],

                           "question": "Wolisz słodki, kwaśny, czy umiarkowany smak?",
                           "answers":
                           {
                               "Słodki":{"filter": ["Juiced Khaotic", "Mango Loco Juiced", "Pacific Punch", "Pipeline Punch", "Basic", "Juiced Monarch",]},
                               "Umiarkowany":{"filter": ["The Doctor", "VR46"]},
                               "Kwaśny":{"filter": ["Bad Apple", "Aussie Lemonade Juiced"]}
                           } 
                        }
                    }
                }
            }
        }
    }
}

def intersection(candidates: Set[str], filters: List[str]) -> Set[str]:
    if not filters:
        return candidates
    return candidates.intersection(set(filters))

class QuizGUI:
    def __init__(self, root_window, tree: Dict[str, Any], full_list: List[str]):
        self.root_window = root_window
        self.tree = tree
        self.full_list = full_list
        self.candidates: Set[str] = set(full_list)
        self.node = tree

        self.bg_color = "#5a5a5a"
        self.btn_color = "#424242"
        self.text_color = "#d1b1b1"

        root_window.title("Jakie Monstery do Ciebie pasują?")
        root_window.geometry("700x500")
        root_window.minsize(600, 400)
        root_window.configure(bg=self.bg_color)

        top_frame = tk.Frame(root_window, bg=self.bg_color)
        top_frame.pack(fill=tk.X, pady=(8, 0), padx=8)

        title = tk.Label(top_frame, text="Jakie Monstery do Ciebie pasują?", font=("Segoe UI", 16, "bold"),
                 bg=self.bg_color, fg=self.text_color, anchor='center')
        title.pack(side=tk.LEFT, fill=tk.X, expand=True)

        quit_btn = tk.Button(top_frame, text="Zakończ", command=self.on_quit,
                     bg=self.btn_color, fg=self.text_color, activebackground=self.btn_color,
                     relief=tk.FLAT)
        quit_btn.pack(side=tk.RIGHT)


        self.card = tk.Frame(root_window, bg=self.bg_color, padx=12, pady=12)
        self.card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.info_label = tk.Label(self.card, text="Liczba pasujących smaków: ?",
                                   font=("Segoe UI", 10), bg=self.bg_color, fg=self.text_color)
        self.info_label.pack(pady=(0, 8))

        self.question_label = tk.Label(self.card, text="", wraplength=650, font=("Segoe UI", 12),
                                       bg=self.bg_color, fg=self.text_color, justify=tk.LEFT)
        self.question_label.pack(pady=(0, 10))

        self.options_frame = tk.Frame(self.card, bg=self.bg_color)
        self.options_frame.pack(fill=tk.X)

        self.results_frame = tk.Frame(root_window, bg=self.bg_color, padx=10, pady=10)

        self.apply_filter_if_any(self.node)
        self.show_node()

    def clear_options(self):
        for child in self.options_frame.winfo_children():
            child.destroy()

    def show_node(self):
        self.info_label.config(text=f"Liczba pasujących smaków: {len(self.candidates)}")

        if "question" not in self.node:
            self.show_results()
            return

        question = self.node.get("question", "")
        self.question_label.config(text=question)

        answers = self.node.get("answers", {})
        options = list(answers.keys())
        self.clear_options()

        for opt in options:
            btn = tk.Button(self.options_frame, text=opt, command=lambda o=opt: self.on_option(o),
                            bg=self.btn_color, fg=self.text_color, activebackground=self.btn_color,
                            relief=tk.FLAT, padx=8, pady=6)
            btn.pack(fill=tk.X, pady=6)

        restart_btn = tk.Button(self.options_frame, text="Restart", command=self.on_restart,
                                bg=self.btn_color, fg=self.text_color, activebackground=self.btn_color,
                                relief=tk.FLAT, padx=8, pady=6)
        restart_btn.pack(fill=tk.X, pady=(12, 0))

    def apply_filter_if_any(self, node):
        if "filter" in node and isinstance(node["filter"], list):
            self.candidates = intersection(self.candidates, node["filter"])

    def on_option(self, opt: str):
        answers = self.node.get("answers", {})
        if opt not in answers:
            messagebox.showerror("Błąd", "Wybrana opcja nie istnieje w drzewie.")
            return
        self.node = answers[opt]
        self.apply_filter_if_any(self.node)
        self.show_node()

    def show_results(self):
        self.card.forget()
        for child in self.results_frame.winfo_children():
            child.destroy()
        self.results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        label = tk.Label(self.results_frame, text="Oto pasujące smaki:", font=("Segoe UI", 12, "bold"),
                         bg=self.bg_color, fg=self.text_color)
        label.pack(pady=(0, 5))

        count_lbl = tk.Label(self.results_frame, text=f"Liczba pasujących smaków: {len(self.candidates)}",
                             bg=self.bg_color, fg=self.text_color)
        count_lbl.pack(pady=(0, 5))

        listbox_frame = tk.Frame(self.results_frame, bg=self.bg_color)
        listbox_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        listbox = tk.Listbox(listbox_frame, yscrollcommand=scrollbar.set, bg="#e0e0e0")
        listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=listbox.yview)

        if not self.candidates:
            listbox.insert(tk.END, "Brak pasujących smaków. Spróbuj restartu i innych odpowiedzi.")
        else:
            for m in sorted(self.candidates):
                listbox.insert(tk.END, m)

        btns = tk.Frame(self.results_frame, bg=self.bg_color)
        btns.pack(pady=(8, 0))

        restart = tk.Button(btns, text="Restart", command=self.on_restart,
                            bg=self.btn_color, fg=self.text_color, relief=tk.FLAT, padx=8, pady=6)
        restart.pack(side=tk.LEFT, padx=6)

        quitb = tk.Button(btns, text="Zakończ", command=self.on_quit,
                          bg=self.btn_color, fg=self.text_color, relief=tk.FLAT, padx=8, pady=6)
        quitb.pack(side=tk.LEFT, padx=6)

    def on_restart(self):
        self.candidates = set(self.full_list)
        self.node = self.tree
        self.results_frame.forget()
        self.card.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.apply_filter_if_any(self.node)
        self.show_node()

    def on_quit(self):
        self.root_window.quit()

def main():
    root = tk.Tk()
    app = QuizGUI(root, DRZEWO, FULL_MONSTERS)
    root.mainloop()

if __name__ == "__main__":
    main()