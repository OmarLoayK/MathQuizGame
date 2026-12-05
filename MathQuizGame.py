import tkinter as tk
from tkinter import ttk
import random
import time

# =========================================================
# SETTINGS
# =========================================================

WINDOW_WIDTH = 920
WINDOW_HEIGHT = 650
TOTAL_QUESTIONS = 12
STARTING_LIVES = 3

BG_COLOR = "#f5eee6"
CARD_COLOR = "#fffaf4"
TEXT_COLOR = "#3f3128"
ACCENT = "#9f8772"
ACCENT_DARK = "#7c6758"
GREEN = "#5e8b56"
RED = "#b85c5c"
BLUE = "#6d7ea6"
GOLD = "#c6923d"
ENTRY_BG = "#fcf7f1"

FONT_TITLE = ("Helvetica", 24, "bold")
FONT_SUBTITLE = ("Helvetica", 12)
FONT_LABEL = ("Helvetica", 13, "bold")
FONT_TEXT = ("Helvetica", 12)
FONT_QUESTION = ("Helvetica", 18, "bold")
FONT_BUTTON = ("Helvetica", 12, "bold")
FONT_SMALL = ("Helvetica", 11)

# =========================================================
# HELPERS
# =========================================================

def clean_text(text):
    return text.strip().lower().replace(" ", "")

def is_number(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

def numbers_match(a, b, tolerance=0.0001):
    return abs(float(a) - float(b)) < tolerance

def format_number(value):
    if isinstance(value, float):
        if value.is_integer():
            return str(int(value))
        return f"{value:.4f}".rstrip("0").rstrip(".")
    return str(value)

def check_answer(user_answer, correct_answer, alternates=None):
    if alternates is None:
        alternates = []

    user_clean = clean_text(str(user_answer))
    accepted = [clean_text(str(correct_answer))]

    for alt in alternates:
        accepted.append(clean_text(str(alt)))

    for ans in accepted:
        if is_number(user_clean) and is_number(ans):
            if numbers_match(user_clean, ans):
                return True
        else:
            if user_clean == ans:
                return True

    return False

def shuffle_options(correct_answer, wrong_answers):
    options = [str(correct_answer)] + [str(x) for x in wrong_answers]
    unique = []

    for item in options:
        if item not in unique:
            unique.append(item)

    while len(unique) < 4:
        filler = str(random.randint(-20, 50))
        if filler not in unique:
            unique.append(filler)

    random.shuffle(unique)
    return unique[:4]

def time_string(seconds):
    minutes = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{minutes}:{secs:02d}"

# =========================================================
# QUESTION GENERATORS
# Each returns:
# {
#   "question": str,
#   "answer": str/int/float,
#   "alternates": [],
#   "wrong_choices": []
# }
# =========================================================

# ---------------- Arithmetic ----------------

def arithmetic_add_sub(difficulty):
    ranges = {
        "Easy": (1, 20),
        "Medium": (-75, 150),
        "Hard": (-300, 500)
    }
    low, high = ranges[difficulty]
    a = random.randint(low, high)
    b = random.randint(low, high)

    if random.choice([True, False]):
        question = f"What is {a} + {b}?"
        answer = a + b
    else:
        question = f"What is {a} - {b}?"
        answer = a - b

    wrong = [answer + random.randint(1, 10), answer - random.randint(1, 10), answer + random.randint(11, 20)]

    return {
        "question": question,
        "answer": answer,
        "alternates": [],
        "wrong_choices": wrong
    }

def arithmetic_multiply(difficulty):
    ranges = {
        "Easy": (1, 12),
        "Medium": (-15, 20),
        "Hard": (-25, 30)
    }
    low, high = ranges[difficulty]
    a = random.randint(low, high)
    b = random.randint(low, high)

    answer = a * b
    wrong = [answer + random.randint(2, 9), answer - random.randint(2, 9), answer + random.choice([-12, 12])]

    return {
        "question": f"What is {a} × {b}?",
        "answer": answer,
        "alternates": [],
        "wrong_choices": wrong
    }

def arithmetic_division(difficulty):
    ranges = {
        "Easy": (1, 10),
        "Medium": (1, 20),
        "Hard": (2, 30)
    }
    low, high = ranges[difficulty]
    divisor = random.randint(low, high)
    quotient = random.randint(-high, high)
    dividend = divisor * quotient

    answer = quotient
    wrong = [answer + 1, answer - 1, answer + random.randint(2, 5)]

    return {
        "question": f"What is {dividend} ÷ {divisor}?",
        "answer": answer,
        "alternates": [],
        "wrong_choices": wrong
    }

def arithmetic_power_root(difficulty):
    if random.choice([True, False]):
        if difficulty == "Easy":
            base = random.randint(2, 6)
            exp = 2
        elif difficulty == "Medium":
            base = random.randint(2, 8)
            exp = random.randint(2, 3)
        else:
            base = random.randint(2, 10)
            exp = random.randint(2, 4)

        answer = base ** exp
        wrong = [answer + 1, answer - 1, answer + random.randint(2, 10)]

        return {
            "question": f"What is {base}^{exp}?",
            "answer": answer,
            "alternates": [],
            "wrong_choices": wrong
        }
    else:
        if difficulty == "Easy":
            root = random.randint(2, 12)
        elif difficulty == "Medium":
            root = random.randint(2, 18)
        else:
            root = random.randint(2, 25)

        number = root * root
        wrong = [root + 1, root - 1, root + random.randint(2, 4)]

        return {
            "question": f"What is √{number}?",
            "answer": root,
            "alternates": [],
            "wrong_choices": wrong
        }

# ---------------- Algebra ----------------

def algebra_solve_linear(difficulty):
    if difficulty == "Easy":
        x = random.randint(-10, 10)
        a = random.randint(1, 8)
        b = random.randint(-10, 10)
    elif difficulty == "Medium":
        x = random.randint(-15, 15)
        a = random.randint(2, 12)
        b = random.randint(-20, 20)
    else:
        x = random.randint(-20, 20)
        a = random.randint(2, 15)
        b = random.randint(-30, 30)

    c = a * x + b

    question = f"Solve for x: {a}x + {b} = {c}"
    wrong = [x + 1, x - 1, x + random.randint(2, 5)]

    return {
        "question": question,
        "answer": x,
        "alternates": [],
        "wrong_choices": wrong
    }

def algebra_expand(difficulty):
    if difficulty == "Easy":
        a = random.randint(1, 5)
        b = random.randint(1, 9)
    elif difficulty == "Medium":
        a = random.randint(2, 9)
        b = random.randint(-12, 12)
    else:
        a = random.randint(2, 12)
        b = random.randint(-15, 15)

    question = f"Expand: {a}(x + {b})"
    answer = f"{a}x+{a*b}"
    alt1 = f"{a*b}+{a}x"

    wrong = [
        f"{a}x+{b}",
        f"{a+b}x",
        f"{a}x+{a+b}"
    ]

    return {
        "question": question,
        "answer": answer,
        "alternates": [alt1],
        "wrong_choices": wrong
    }

def algebra_slope(difficulty):
    if difficulty == "Easy":
        x1, y1 = random.randint(0, 5), random.randint(0, 5)
        x2, y2 = random.randint(6, 10), random.randint(6, 10)
    elif difficulty == "Medium":
        x1, y1 = random.randint(-6, 6), random.randint(-6, 6)
        x2, y2 = random.randint(-6, 6), random.randint(-6, 6)
    else:
        x1, y1 = random.randint(-10, 10), random.randint(-10, 10)
        x2, y2 = random.randint(-10, 10), random.randint(-10, 10)

    while x1 == x2:
        x2 = random.randint(-10, 10)

    num = y2 - y1
    den = x2 - x1

    if den == 1:
        answer = str(num)
        alternates = [f"{num}/1"]
    elif num % den == 0:
        answer = str(num // den)
        alternates = [f"{num}/{den}"]
    else:
        answer = f"{num}/{den}"
        alternates = []

    wrong = [
        f"{den}/{num}" if num != 0 else "0",
        str(num + den),
        str(num - den)
    ]

    return {
        "question": f"What is the slope between ({x1}, {y1}) and ({x2}, {y2})?",
        "answer": answer,
        "alternates": alternates,
        "wrong_choices": wrong
    }

def algebra_evaluate_expression(difficulty):
    if difficulty == "Easy":
        x = random.randint(1, 6)
        a = random.randint(1, 4)
        b = random.randint(1, 6)
        c = random.randint(0, 5)
    elif difficulty == "Medium":
        x = random.randint(-6, 6)
        a = random.randint(1, 6)
        b = random.randint(-8, 8)
        c = random.randint(-6, 6)
    else:
        x = random.randint(-10, 10)
        a = random.randint(1, 8)
        b = random.randint(-12, 12)
        c = random.randint(-10, 10)

    answer = a * (x ** 2) + b * x + c
    wrong = [answer + 1, answer - 1, answer + random.randint(2, 8)]

    return {
        "question": f"Evaluate {a}x^2 + {b}x + {c} when x = {x}",
        "answer": answer,
        "alternates": [],
        "wrong_choices": wrong
    }

# ---------------- Calculus ----------------

def calculus_derivative_power(difficulty):
    if difficulty == "Easy":
        coeff = random.randint(1, 6)
        exp = random.randint(2, 3)
    elif difficulty == "Medium":
        coeff = random.randint(2, 9)
        exp = random.randint(2, 5)
    else:
        coeff = random.randint(2, 12)
        exp = random.randint(2, 6)

    new_coeff = coeff * exp
    new_exp = exp - 1

    if new_exp == 1:
        answer = f"{new_coeff}x"
    else:
        answer = f"{new_coeff}x^{new_exp}"

    wrong = [
        f"{coeff}x^{new_exp}",
        f"{new_coeff}x^{exp}",
        f"{coeff+exp}x^{new_exp}"
    ]

    return {
        "question": f"What is the derivative of {coeff}x^{exp}?",
        "answer": answer,
        "alternates": [],
        "wrong_choices": wrong
    }

def calculus_derivative_special(difficulty):
    choice = random.choice(["sin", "cos", "ln", "exp"])

    if choice == "sin":
        return {
            "question": "What is the derivative of sin(x)?",
            "answer": "cos(x)",
            "alternates": ["cosx"],
            "wrong_choices": ["sin(x)", "-cos(x)", "-sin(x)"]
        }
    elif choice == "cos":
        return {
            "question": "What is the derivative of cos(x)?",
            "answer": "-sin(x)",
            "alternates": ["-sinx"],
            "wrong_choices": ["sin(x)", "cos(x)", "-cos(x)"]
        }
    elif choice == "ln":
        return {
            "question": "What is the derivative of ln(x)?",
            "answer": "1/x",
            "alternates": [],
            "wrong_choices": ["x", "ln(x)", "e^x"]
        }
    else:
        return {
            "question": "What is the derivative of e^x?",
            "answer": "e^x",
            "alternates": ["exp(x)"],
            "wrong_choices": ["x e^(x-1)", "1/x", "x^e"]
        }

def calculus_integral(difficulty):
    if random.choice([True, False]):
        if difficulty == "Easy":
            const = random.randint(2, 8)
        elif difficulty == "Medium":
            const = random.randint(2, 12)
        else:
            const = random.randint(2, 18)

        answer = f"{const}x+C"
        wrong = [f"{const}+C", f"x^{const}+C", f"{const}x"]
        return {
            "question": f"What is the integral of {const} dx?",
            "answer": answer,
            "alternates": [f"{const}x+c"],
            "wrong_choices": wrong
        }
    else:
        if difficulty == "Easy":
            exp = 1
        elif difficulty == "Medium":
            exp = random.randint(1, 3)
        else:
            exp = random.randint(1, 5)

        coeff = exp + 1
        new_exp = exp + 1
        answer = f"x^{new_exp}+C"
        wrong = [f"{coeff}x^{exp}+C", f"x^{exp}+C", f"x^{new_exp}"]

        return {
            "question": f"What is the integral of {coeff}x^{exp} dx?",
            "answer": answer,
            "alternates": [f"x^{new_exp}+c"],
            "wrong_choices": wrong
        }

def calculus_limit(difficulty):
    if difficulty == "Easy":
        a = random.randint(1, 3)
        b = random.randint(-4, 4)
        c = random.randint(-5, 5)
        x_val = random.randint(-3, 3)
    elif difficulty == "Medium":
        a = random.randint(1, 4)
        b = random.randint(-8, 8)
        c = random.randint(-8, 8)
        x_val = random.randint(-5, 5)
    else:
        a = random.randint(1, 6)
        b = random.randint(-10, 10)
        c = random.randint(-10, 10)
        x_val = random.randint(-6, 6)

    answer = a * (x_val ** 2) + b * x_val + c
    wrong = [answer + 1, answer - 1, answer + random.randint(2, 7)]

    return {
        "question": f"Evaluate the limit as x approaches {x_val} of {a}x^2 + {b}x + {c}",
        "answer": answer,
        "alternates": [],
        "wrong_choices": wrong
    }

# =========================================================
# QUESTION POOLS
# =========================================================

CATEGORY_POOLS = {
    "Arithmetic": [
        arithmetic_add_sub,
        arithmetic_multiply,
        arithmetic_division,
        arithmetic_power_root
    ],
    "Algebra": [
        algebra_solve_linear,
        algebra_expand,
        algebra_slope,
        algebra_evaluate_expression
    ],
    "Calculus": [
        calculus_derivative_power,
        calculus_derivative_special,
        calculus_integral,
        calculus_limit
    ]
}

# =========================================================
# MAIN APP
# =========================================================

class CozyQuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cozy Math Quiz")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.timer_job = None

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor="#eadfd4",
            background=ACCENT,
            bordercolor="#eadfd4",
            lightcolor=ACCENT,
            darkcolor=ACCENT,
            thickness=18
        )

        self.difficulty_var = tk.StringVar(value="Medium")
        self.category_var = tk.StringVar(value="Mixed")
        self.mode_var = tk.StringVar(value="Typed")

        self.question_number = 0
        self.score = 0
        self.lives = STARTING_LIVES
        self.streak = 0
        self.correct_count = 0
        self.current_question = None
        self.used_questions = set()
        self.game_running = False
        self.start_time = None
        self.elapsed_seconds = 0

        self.mc_selected = tk.StringVar(value="")
        self.main_frame = tk.Frame(self.root, bg=BG_COLOR)
        self.main_frame.pack(fill="both", expand=True)

        self.show_start_screen()

    # -----------------------------------------------------
    # UI HELPERS
    # -----------------------------------------------------

    def clear_main(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def make_button(self, parent, text, command, width=14):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=FONT_BUTTON,
            bg=ACCENT,
            fg="white",
            activebackground=ACCENT_DARK,
            activeforeground="white",
            relief="flat",
            width=width,
            cursor="hand2",
            pady=8
        )

    def make_card(self):
        card = tk.Frame(self.main_frame, bg=CARD_COLOR, bd=0, highlightthickness=0)
        card.pack(padx=30, pady=20, fill="both", expand=True)
        return card

    # -----------------------------------------------------
    # START SCREEN
    # -----------------------------------------------------

    def show_start_screen(self):
        self.stop_timer()
        self.game_running = False
        self.clear_main()

        title = tk.Label(
            self.main_frame,
            text="General Math & Calculus Quiz",
            font=FONT_TITLE,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        )
        title.pack(pady=(25, 6))

        subtitle = tk.Label(
            self.main_frame,
            text="Random questions • lives • streaks • clean practice",
            font=FONT_SUBTITLE,
            bg=BG_COLOR,
            fg=TEXT_COLOR
        )
        subtitle.pack(pady=(0, 15))

        card = self.make_card()

        settings_frame = tk.Frame(card, bg=CARD_COLOR)
        settings_frame.pack(pady=20)

        # Difficulty
        diff_label = tk.Label(settings_frame, text="Difficulty", font=FONT_LABEL, bg=CARD_COLOR, fg=TEXT_COLOR)
        diff_label.grid(row=0, column=0, padx=20, pady=(10, 6), sticky="w")

        diff_menu = ttk.Combobox(
            settings_frame,
            textvariable=self.difficulty_var,
            values=["Easy", "Medium", "Hard"],
            state="readonly",
            width=18
        )
        diff_menu.grid(row=1, column=0, padx=20, pady=(0, 20))

        # Category
        cat_label = tk.Label(settings_frame, text="Category", font=FONT_LABEL, bg=CARD_COLOR, fg=TEXT_COLOR)
        cat_label.grid(row=0, column=1, padx=20, pady=(10, 6), sticky="w")

        cat_menu = ttk.Combobox(
            settings_frame,
            textvariable=self.category_var,
            values=["Mixed", "Arithmetic", "Algebra", "Calculus"],
            state="readonly",
            width=18
        )
        cat_menu.grid(row=1, column=1, padx=20, pady=(0, 20))

        # Mode
        mode_label = tk.Label(settings_frame, text="Answer Mode", font=FONT_LABEL, bg=CARD_COLOR, fg=TEXT_COLOR)
        mode_label.grid(row=0, column=2, padx=20, pady=(10, 6), sticky="w")

        mode_menu = ttk.Combobox(
            settings_frame,
            textvariable=self.mode_var,
            values=["Typed", "Multiple Choice"],
            state="readonly",
            width=18
        )
        mode_menu.grid(row=1, column=2, padx=20, pady=(0, 20))

        info_box = tk.Label(
            card,
            text=(
                "Game features:\n"
                "• 12 questions per round\n"
                "• 3 lives\n"
                "• streak bonuses every 3 correct answers in a row\n"
                "• timer counts up during the round\n"
                "• question history reduces repeats"
            ),
            font=FONT_TEXT,
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            justify="left"
        )
        info_box.pack(pady=20)

        start_btn = self.make_button(card, "Start Game", self.start_game, width=18)
        start_btn.pack(pady=(10, 25))

    # -----------------------------------------------------
    # GAME SETUP
    # -----------------------------------------------------

    def start_game(self):
        self.stop_timer()
        self.question_number = 0
        self.score = 0
        self.lives = STARTING_LIVES
        self.streak = 0
        self.correct_count = 0
        self.current_question = None
        self.used_questions = set()
        self.elapsed_seconds = 0
        self.start_time = time.time()
        self.game_running = True

        self.build_game_screen()
        self.load_question()
        self.update_timer()

    def stop_timer(self):
        if self.timer_job is not None:
            try:
                self.root.after_cancel(self.timer_job)
            except:
                pass
        self.timer_job = None

    def build_game_screen(self):
        self.clear_main()

        top_title = tk.Label(
            self.main_frame,
            text="General Math Quiz",
            font=("Helvetica", 22, "bold"),
            bg=BG_COLOR,
            fg=TEXT_COLOR
        )
        top_title.pack(pady=(18, 8))

        self.card = self.make_card()

        self.top_bar = tk.Frame(self.card, bg=CARD_COLOR)
        self.top_bar.pack(fill="x", padx=25, pady=(22, 10))

        self.progress_text = tk.Label(self.top_bar, text="", font=FONT_LABEL, bg=CARD_COLOR, fg=BLUE)
        self.progress_text.pack(side="left")

        self.timer_label = tk.Label(self.top_bar, text="Time: 0:00", font=FONT_LABEL, bg=CARD_COLOR, fg=TEXT_COLOR)
        self.timer_label.pack(side="right", padx=(10, 0))

        self.stats_bar = tk.Frame(self.card, bg=CARD_COLOR)
        self.stats_bar.pack(fill="x", padx=25, pady=(0, 10))

        self.score_label = tk.Label(self.stats_bar, text="Score: 0", font=FONT_LABEL, bg=CARD_COLOR, fg=GREEN)
        self.score_label.pack(side="left", padx=(0, 16))

        self.lives_label = tk.Label(self.stats_bar, text="Lives: ♥♥♥", font=FONT_LABEL, bg=CARD_COLOR, fg=RED)
        self.lives_label.pack(side="left", padx=(0, 16))

        self.streak_label = tk.Label(self.stats_bar, text="Streak: 0", font=FONT_LABEL, bg=CARD_COLOR, fg=GOLD)
        self.streak_label.pack(side="left")

        self.progress_bar = ttk.Progressbar(
            self.card,
            style="Custom.Horizontal.TProgressbar",
            length=760,
            maximum=TOTAL_QUESTIONS
        )
        self.progress_bar.pack(pady=(8, 18))

        self.question_label = tk.Label(
            self.card,
            text="",
            font=FONT_QUESTION,
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            wraplength=760,
            justify="center"
        )
        self.question_label.pack(padx=25, pady=(20, 24))

        self.answer_frame = tk.Frame(self.card, bg=CARD_COLOR)
        self.answer_frame.pack(pady=(0, 10))

        self.entry_answer = tk.Entry(
            self.answer_frame,
            font=("Helvetica", 15),
            justify="center",
            width=28,
            bg=ENTRY_BG,
            fg=TEXT_COLOR,
            relief="flat"
        )
        self.entry_answer.bind("<Return>", lambda event: self.submit_answer())

        self.mc_frame = tk.Frame(self.answer_frame, bg=CARD_COLOR)
        self.mc_buttons = []

        for i in range(4):
            btn = tk.Radiobutton(
                self.mc_frame,
                text="",
                variable=self.mc_selected,
                value="",
                font=FONT_TEXT,
                bg=CARD_COLOR,
                fg=TEXT_COLOR,
                activebackground=CARD_COLOR,
                selectcolor="#efe2d5",
                anchor="w",
                justify="left",
                wraplength=600
            )
            btn.pack(fill="x", pady=5, anchor="w")
            self.mc_buttons.append(btn)

        self.feedback_label = tk.Label(
            self.card,
            text="Choose your settings and start answering.",
            font=FONT_TEXT,
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            wraplength=760,
            justify="center"
        )
        self.feedback_label.pack(padx=25, pady=(20, 14))

        self.button_frame = tk.Frame(self.card, bg=CARD_COLOR)
        self.button_frame.pack(pady=(8, 25))

        self.submit_btn = self.make_button(self.button_frame, "Submit", self.submit_answer, width=12)
        self.submit_btn.grid(row=0, column=0, padx=8)

        self.next_btn = self.make_button(self.button_frame, "Next", self.next_question, width=12)
        self.next_btn.grid(row=0, column=1, padx=8)
        self.next_btn.config(state="disabled")

        self.restart_btn = self.make_button(self.button_frame, "Restart", self.show_start_screen, width=12)
        self.restart_btn.grid(row=0, column=2, padx=8)

    # -----------------------------------------------------
    # TIMER
    # -----------------------------------------------------

    def update_timer(self):
        if not self.game_running:
            self.timer_job = None
            return

        try:
            self.elapsed_seconds = time.time() - self.start_time
            self.timer_label.config(text=f"Time: {time_string(self.elapsed_seconds)}")
            self.timer_job = self.root.after(200, self.update_timer)
        except tk.TclError:
            self.timer_job = None

    # -----------------------------------------------------
    # QUESTION GENERATION
    # -----------------------------------------------------

    def get_pool_for_current_category(self):
        category = self.category_var.get()

        if category == "Mixed":
            pool = []
            for functions in CATEGORY_POOLS.values():
                pool.extend(functions)
            return pool

        return CATEGORY_POOLS[category]

    def generate_unique_question(self):
        pool = self.get_pool_for_current_category()
        difficulty = self.difficulty_var.get()

        attempts = 0
        while attempts < 100:
            generator = random.choice(pool)
            q = generator(difficulty)
            q_key = q["question"]

            if q_key not in self.used_questions:
                self.used_questions.add(q_key)
                return q

            attempts += 1

        q = random.choice(pool)(difficulty)
        return q

    def load_question(self):
        if self.question_number >= TOTAL_QUESTIONS or self.lives <= 0:
            self.end_game()
            return

        self.current_question = self.generate_unique_question()

        self.question_label.config(text=self.current_question["question"])
        self.progress_text.config(text=f"Question {self.question_number + 1} / {TOTAL_QUESTIONS}")
        self.progress_bar["value"] = self.question_number
        self.score_label.config(text=f"Score: {self.score}")
        self.lives_label.config(text=f"Lives: {'♥' * self.lives}")
        self.streak_label.config(text=f"Streak: {self.streak}")
        self.feedback_label.config(
            text="Answer the question, then press Submit.",
            fg=TEXT_COLOR
        )

        self.submit_btn.config(state="normal")
        self.next_btn.config(state="disabled")

        mode = self.mode_var.get()

        self.entry_answer.pack_forget()
        self.mc_frame.pack_forget()

        if mode == "Typed":
            self.entry_answer.delete(0, tk.END)
            self.entry_answer.pack(pady=(0, 8), ipadx=8, ipady=8)
            self.entry_answer.focus()
        else:
            self.mc_selected.set("")
            options = shuffle_options(
                self.current_question["answer"],
                self.current_question["wrong_choices"]
            )

            for i, option in enumerate(options):
                self.mc_buttons[i].config(text=option, value=option)

            self.mc_frame.pack(pady=(0, 8), anchor="w")

    # -----------------------------------------------------
    # GAMEPLAY
    # -----------------------------------------------------

    def get_user_answer(self):
        if self.mode_var.get() == "Typed":
            return self.entry_answer.get().strip()
        return self.mc_selected.get().strip()

    def submit_answer(self):
        if not self.current_question:
            return

        user_answer = self.get_user_answer()

        if user_answer == "":
            self.feedback_label.config(
                text="Please enter or select an answer first.",
                fg=RED
            )
            return

        correct = check_answer(
            user_answer,
            self.current_question["answer"],
            self.current_question["alternates"]
        )

        if correct:
            self.correct_count += 1
            self.streak += 1
            points_earned = 1
            bonus_text = ""

            if self.streak > 0 and self.streak % 3 == 0:
                points_earned += 1
                bonus_text = "  |  Streak bonus +1 point!"

            self.score += points_earned

            self.feedback_label.config(
                text=f"Correct. Your answer: {user_answer}  |  +{points_earned} point(s){bonus_text}",
                fg=GREEN
            )
        else:
            self.streak = 0
            self.lives -= 1

            if self.lives > 0:
                extra = f"  |  Lives left: {self.lives}"
            else:
                extra = "  |  No lives left."

            self.feedback_label.config(
                text=(
                    f"Wrong. Your answer: {user_answer}  |  "
                    f"Correct answer: {self.current_question['answer']}{extra}"
                ),
                fg=RED
            )

        self.score_label.config(text=f"Score: {self.score}")
        self.lives_label.config(text=f"Lives: {'♥' * self.lives}")
        self.streak_label.config(text=f"Streak: {self.streak}")

        self.submit_btn.config(state="disabled")
        self.next_btn.config(state="normal")

        if self.lives <= 0:
            self.next_btn.config(text="Finish")
        else:
            self.next_btn.config(text="Next")

    def next_question(self):
        self.question_number += 1

        if self.lives <= 0 or self.question_number >= TOTAL_QUESTIONS:
            self.end_game()
        else:
            self.load_question()

    # -----------------------------------------------------
    # END SCREEN
    # -----------------------------------------------------

    def end_game(self):
        self.game_running = False
        self.stop_timer()
        self.progress_bar["value"] = min(self.question_number, TOTAL_QUESTIONS)

        for widget in self.card.winfo_children():
            widget.destroy()

        final_frame = tk.Frame(self.card, bg=CARD_COLOR)
        final_frame.pack(fill="both", expand=True, pady=30)

        title = tk.Label(
            final_frame,
            text="Round Complete",
            font=("Helvetica", 26, "bold"),
            bg=CARD_COLOR,
            fg=TEXT_COLOR
        )
        title.pack(pady=(10, 20))

        total_answered = self.question_number
        if self.lives <= 0 and self.question_number < TOTAL_QUESTIONS:
            total_answered = self.question_number

        total_time = time_string(self.elapsed_seconds)

        if self.score >= 14:
            result_text = "Amazing job."
            result_color = GREEN
        elif self.score >= 9:
            result_text = "Nice work."
            result_color = BLUE
        else:
            result_text = "Good practice round."
            result_color = GOLD

        result_label = tk.Label(
            final_frame,
            text=result_text,
            font=("Helvetica", 18, "bold"),
            bg=CARD_COLOR,
            fg=result_color
        )
        result_label.pack(pady=(0, 18))

        summary = (
            f"Difficulty: {self.difficulty_var.get()}\n"
            f"Category: {self.category_var.get()}\n"
            f"Mode: {self.mode_var.get()}\n\n"
            f"Final score: {self.score}\n"
            f"Correct answers: {self.correct_count}\n"
            f"Questions reached: {min(self.question_number, TOTAL_QUESTIONS)} / {TOTAL_QUESTIONS}\n"
            f"Lives remaining: {self.lives}\n"
            f"Total time: {total_time}"
        )

        summary_label = tk.Label(
            final_frame,
            text=summary,
            font=("Helvetica", 13),
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            justify="center"
        )
        summary_label.pack(pady=15)

        button_row = tk.Frame(final_frame, bg=CARD_COLOR)
        button_row.pack(pady=25)

        play_again_btn = self.make_button(button_row, "Play Again", self.start_game, width=14)
        play_again_btn.grid(row=0, column=0, padx=10)

        settings_btn = self.make_button(button_row, "Back to Menu", self.show_start_screen, width=14)
        settings_btn.grid(row=0, column=1, padx=10)

# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = CozyQuizApp(root)
    root.mainloop()