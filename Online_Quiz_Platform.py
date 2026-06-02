import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
from dataclasses import dataclass, field
from typing import Callable
from enum import Enum


class Difficulty(Enum):
    EASY = ("Easy", 10, "🌱", "#4CAF50")
    MEDIUM = ("Medium", 20, "🔥", "#FF9800")
    HARD = ("Hard", 30, "💀", "#F44336")
    
    def __init__(self, label: str, points: int, emoji: str, color: str):
        self.label = label
        self.points = points
        self.emoji = emoji
        self.color = color


@dataclass
class Question:
    text: str
    options: list[str]
    correct_index: int
    difficulty: Difficulty
    category: str = "General"
    
    def is_correct(self, answer_index: int) -> bool:
        return answer_index == self.correct_index


@dataclass
class QuizResult:
    question: Question
    selected_index: int | None
    time_taken: float
    
    @property
    def is_correct(self) -> bool:
        return self.selected_index == self.question.correct_index
    
    @property
    def points_earned(self) -> int:
        if self.is_correct:
            # Bonus points for fast answers
            time_bonus = max(0, int((30 - self.time_taken) / 3))
            return self.question.difficulty.points + time_bonus
        return 0


@dataclass
class PlayerStats:
    total_points: int = 0
    quizzes_completed: int = 0
    correct_answers: int = 0
    total_questions: int = 0
    achievements: list[str] = field(default_factory=list)
    
    @property
    def accuracy(self) -> float:
        if self.total_questions == 0:
            return 0
        return (self.correct_answers / self.total_questions) * 100
    
    def get_rank(self) -> tuple[str, str]:
        """Returns (rank_name, emoji) based on total points."""
        ranks = [
            (0, "Beginner", "🐣"),
            (100, "Learner", "📚"),
            (300, "Scholar", "🎓"),
            (600, "Expert", "🧠"),
            (1000, "Master", "👑"),
            (2000, "Legend", "🏆"),
        ]
        for threshold, name, emoji in reversed(ranks):
            if self.total_points >= threshold:
                return name, emoji
        return "Beginner", "🐣"


class QuestionBank:
    """Stores and manages quiz questions by category and difficulty."""
    
    def __init__(self):
        self.questions: dict[Difficulty, list[Question]] = {
            Difficulty.EASY: [],
            Difficulty.MEDIUM: [],
            Difficulty.HARD: [],
        }
        self._load_default_questions()
    
    def _load_default_questions(self):
        """Load a variety of fun educational questions."""
        
        # EASY QUESTIONS
        easy_questions = [
            ("What color do you get when you mix red and yellow?", 
             ["Green", "Orange", "Purple", "Blue"], 1, "Art"),
            ("How many legs does a spider have?", 
             ["6", "8", "10", "4"], 1, "Science"),
            ("What is the largest planet in our solar system?", 
             ["Earth", "Mars", "Jupiter", "Saturn"], 2, "Space"),
            ("What do bees make?", 
             ["Milk", "Honey", "Sugar", "Bread"], 1, "Nature"),
            ("How many days are in a week?", 
             ["5", "6", "7", "8"], 2, "Math"),
            ("What is the opposite of 'hot'?", 
             ["Warm", "Cold", "Cool", "Freezing"], 1, "Language"),
            ("Which animal says 'moo'?", 
             ["Dog", "Cat", "Cow", "Pig"], 2, "Animals"),
            ("What shape has three sides?", 
             ["Square", "Circle", "Triangle", "Rectangle"], 2, "Math"),
            ("What is H2O commonly known as?", 
             ["Air", "Water", "Fire", "Salt"], 1, "Science"),
            ("Which fruit is yellow and curved?", 
             ["Apple", "Orange", "Banana", "Grape"], 2, "Food"),
        ]
        
        # MEDIUM QUESTIONS
        medium_questions = [
            ("What is the capital of France?", 
             ["London", "Berlin", "Paris", "Madrid"], 2, "Geography"),
            ("Who painted the Mona Lisa?", 
             ["Van Gogh", "Da Vinci", "Picasso", "Monet"], 1, "Art"),
            ("What is the chemical symbol for gold?", 
             ["Go", "Gd", "Au", "Ag"], 2, "Science"),
            ("How many bones are in the adult human body?", 
             ["186", "206", "226", "256"], 1, "Biology"),
            ("What year did World War II end?", 
             ["1943", "1944", "1945", "1946"], 2, "History"),
            ("What is the smallest prime number?", 
             ["0", "1", "2", "3"], 2, "Math"),
            ("Which planet is known as the Red Planet?", 
             ["Venus", "Mars", "Jupiter", "Mercury"], 1, "Space"),
            ("What is the longest river in the world?", 
             ["Amazon", "Nile", "Mississippi", "Yangtze"], 1, "Geography"),
            ("What does CPU stand for?", 
             ["Central Process Unit", "Central Processing Unit", 
              "Computer Personal Unit", "Central Program Utility"], 1, "Technology"),
            ("How many continents are there?", 
             ["5", "6", "7", "8"], 2, "Geography"),
        ]
        
        # HARD QUESTIONS
        hard_questions = [
            ("What is the speed of light in km/s (approximately)?", 
             ["100,000", "200,000", "300,000", "400,000"], 2, "Physics"),
            ("In what year was the first iPhone released?", 
             ["2005", "2006", "2007", "2008"], 2, "Technology"),
            ("What is the powerhouse of the cell?", 
             ["Nucleus", "Ribosome", "Mitochondria", "Golgi Body"], 2, "Biology"),
            ("Who wrote 'The Theory of Relativity'?", 
             ["Newton", "Einstein", "Hawking", "Bohr"], 1, "Science"),
            ("What is the largest organ in the human body?", 
             ["Heart", "Liver", "Brain", "Skin"], 3, "Biology"),
            ("What element has the atomic number 79?", 
             ["Silver", "Gold", "Platinum", "Copper"], 1, "Chemistry"),
            ("In computing, what does 'RAM' stand for?", 
             ["Random Access Memory", "Read Access Memory", 
              "Random Array Memory", "Rapid Access Module"], 0, "Technology"),
            ("What is the square root of 144?", 
             ["10", "11", "12", "14"], 2, "Math"),
            ("Which gas makes up about 78% of Earth's atmosphere?", 
             ["Oxygen", "Carbon Dioxide", "Nitrogen", "Argon"], 2, "Science"),
            ("What is the smallest country in the world?", 
             ["Monaco", "Vatican City", "San Marino", "Liechtenstein"], 1, "Geography"),
        ]
        
        for text, options, correct, category in easy_questions:
            self.questions[Difficulty.EASY].append(
                Question(text, options, correct, Difficulty.EASY, category)
            )
        
        for text, options, correct, category in medium_questions:
            self.questions[Difficulty.MEDIUM].append(
                Question(text, options, correct, Difficulty.MEDIUM, category)
            )
        
        for text, options, correct, category in hard_questions:
            self.questions[Difficulty.HARD].append(
                Question(text, options, correct, Difficulty.HARD, category)
            )
    
    def get_questions(self, difficulty: Difficulty, count: int = 5) -> list[Question]:
        """Get random questions for a quiz."""
        available = self.questions[difficulty].copy()
        random.shuffle(available)
        return available[:min(count, len(available))]
    
    def add_question(self, question: Question):
        """Add a custom question to the bank."""
        self.questions[question.difficulty].append(question)


class QuizApp:
    """Main application class for the Quiz Game Platform."""
    
    TIMER_DURATION = 30
    QUESTIONS_PER_QUIZ = 5
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🎮 Quiz Quest - Learn & Play!")
        self.root.geometry("2000x2000")
        self.root.resizable(True,True)
        
        # State
        self.question_bank = QuestionBank()
        self.player_stats = PlayerStats()
        self.current_quiz: list[Question] = []
        self.current_question_index = 0
        self.quiz_results: list[QuizResult] = []
        self.timer_id: str | None = None
        self.time_remaining = self.TIMER_DURATION
        self.question_start_time = 0
        
        # Styling
        self.setup_styles()
        
        # Create main container
        self.main_container = tk.Frame(root, bg="#0f172a")
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Show home screen
        self.show_home_screen()
    
    def setup_styles(self):
        """Configure ttk styles for a modern look."""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Button styles
        style.configure("Game.TButton",
                       font=("Helvetica", 14, "bold"),
                       padding=15)
        
        style.configure("Option.TButton",
                       font=("Helvetica", 12),
                       padding=12)
        
        style.configure("Difficulty.TButton",
                       font=("Helvetica", 16, "bold"),
                       padding=20)
    
    def clear_screen(self):
        """Remove all widgets from main container."""
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        for widget in self.main_container.winfo_children():
            widget.destroy()
    
    def create_header(self, parent: tk.Frame, title: str, subtitle: str = ""):
        """Create a styled header section."""
        header = tk.Frame(parent, bg="#16213e", pady=20)
        header.pack(fill=tk.X)
        
        tk.Label(header, text=title, font=("Helvetica", 28, "bold"),
                fg="#00f5ff", bg="#16213e").pack()
        
        if subtitle:
            tk.Label(header, text=subtitle, font=("Helvetica", 14),
                    fg="#a0a0a0", bg="#16213e").pack(pady=(5, 0))
        
        return header
    
    def show_home_screen(self):
        """Display the main menu."""
        self.clear_screen()
        
        # Background
        self.main_container.configure(bg="#1a1a2e")
        
        # Header
        self.create_header(self.main_container, "🎮 Quiz Quest", 
                          "Learn, Play, and Become a Champion!")
        
        # Stats display
        rank_name, rank_emoji = self.player_stats.get_rank()
        stats_frame = tk.Frame(self.main_container, bg="#1a1a2e", pady=15)
        stats_frame.pack(expand=True,fill=tk.BOTH)
        
        stats_text = f"{rank_emoji} {rank_name}  |  🏆 {self.player_stats.total_points} pts  |  📊 {self.player_stats.accuracy:.0f}% accuracy"
        tk.Label(stats_frame, text=stats_text, font=("Helvetica", 12),
                fg="#00d4ff", bg="#1a1a2e").pack()
        
        # Menu buttons
        button_frame = tk.Frame(self.main_container, bg="#1a1a2e", pady=30)
        button_frame.pack(expand=True)
        
        buttons = [
            ("🎯 Start Quiz", self.show_difficulty_select, "#4CAF50"),
            ("📝 Create Question", self.show_create_question, "#2196F3"),
            ("📊 View Stats", self.show_stats_screen, "#9C27B0"),
            ("❌ Exit", self.root.quit, "#f44336"),
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(button_frame, text=text, font=("Helvetica", 16, "bold"),
                           bg=color, fg="white", width=20, height=2,
                           cursor="hand2", relief=tk.FLAT,
                           activebackground=color, activeforeground="white",
                           command=command)
            btn.pack(pady=10)
            
            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#ffffff", fg=color))
            btn.bind("<Leave>", lambda e, b=btn, c=color: b.configure(bg=c, fg="white"))
        
        # Footer
        tk.Label(self.main_container, text="🌟 Answer fast for bonus points! 🌟",
                font=("Helvetica", 11, "italic"), fg="#666666", 
                bg="#1a1a2e").pack(side=tk.BOTTOM, pady=20)
    
    def show_difficulty_select(self):
        """Display difficulty selection screen."""
        self.clear_screen()
        
        self.create_header(self.main_container, "Choose Your Challenge",
                          "Select a difficulty level")
        
        # Difficulty cards
        cards_frame = tk.Frame(self.main_container, bg="#1a1a2e", pady=40)
        cards_frame.pack(expand=True)
        
        for difficulty in Difficulty:
            card = tk.Frame(cards_frame, bg="#16213e", padx=30, pady=20,
                           relief=tk.RAISED, bd=2)
            card.pack(side=tk.LEFT, padx=20)
            
            tk.Label(card, text=difficulty.emoji, font=("Helvetica", 40),
                    bg="#16213e").pack()
            
            tk.Label(card, text=difficulty.label, font=("Helvetica", 18, "bold"),
                    fg=difficulty.color, bg="#16213e").pack(pady=(10, 5))
            
            tk.Label(card, text=f"{difficulty.points} pts/question",
                    font=("Helvetica", 11), fg="#888888", bg="#16213e").pack()
            
            btn = tk.Button(card, text="PLAY", font=("Helvetica", 12, "bold"),
                           bg=difficulty.color, fg="white", width=10,
                           cursor="hand2", relief=tk.FLAT,
                           command=lambda d=difficulty: self.start_quiz(d))
            btn.pack(pady=(15, 0))
        
        # Back button
        bottom_frame = tk.Frame(self.main_container, bg="#1a1a2e")
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.X)

        tk.Button(bottom_frame, text="← Back to Menu",
         font=("Helvetica", 12),
         bg="#333333", fg="white",
         command=self.show_home_screen).pack(pady=50,padx=20)
    
    def start_quiz(self, difficulty: Difficulty):
        """Initialize and start a new quiz."""
        self.current_quiz = self.question_bank.get_questions(
            difficulty, self.QUESTIONS_PER_QUIZ
        )
        
        if not self.current_quiz:
            messagebox.showwarning("No Questions", 
                                  f"No questions available for {difficulty.label} difficulty!")
            return
        
        self.current_question_index = 0
        self.quiz_results = []
        self.show_question()
    
    def show_question(self):
        """Display the current question."""
        self.clear_screen()
        
        question = self.current_quiz[self.current_question_index]
        
        # Top bar with progress and timer
        top_bar = tk.Frame(self.main_container, bg="#16213e", pady=10)
        top_bar.pack(fill=tk.X)
        
        # Progress
        progress_text = f"Question {self.current_question_index + 1}/{len(self.current_quiz)}"
        tk.Label(top_bar, text=progress_text, font=("Helvetica", 14),
                fg="#ffffff", bg="#16213e").pack(side=tk.LEFT, padx=20)
        
        # Category badge
        tk.Label(top_bar, text=f"📚 {question.category}",
                font=("Helvetica", 12), fg="#00d4ff", bg="#16213e").pack(side=tk.LEFT)
        
        # Timer
        self.timer_label = tk.Label(top_bar, text="⏱️ 30s",
                                   font=("Helvetica", 16, "bold"),
                                   fg="#4CAF50", bg="#16213e")
        self.timer_label.pack(side=tk.RIGHT, padx=20)

        # Bottom control buttons (Skip & Quit)
        control_frame = tk.Frame(self.main_container, bg="#1a1a2e")
        control_frame.pack(pady=20)

        tk.Button(control_frame, text="⏭ Skip",
          font=("Helvetica", 12, "bold"),
          bg="#FF9800", fg="white",
          width=10, cursor="hand2",
          command=lambda: self.submit_answer(None)
          ).pack(side=tk.LEFT, padx=20)
        
        tk.Button(control_frame, text="❌ Quit",
          font=("Helvetica", 12, "bold"),
          bg="#f44336", fg="white",
          width=10, cursor="hand2",
          command=self.show_home_screen
          ).pack(side=tk.LEFT, padx=20)
        
        # Difficulty badge
        tk.Label(top_bar, text=f"{question.difficulty.emoji} {question.difficulty.label}",
                font=("Helvetica", 12), fg=question.difficulty.color,
                bg="#16213e").pack(side=tk.RIGHT, padx=10)
        
        # Progress bar
        progress_frame = tk.Frame(self.main_container, bg="#333333", height=6)
        progress_frame.pack(fill=tk.X)
        progress_fill = tk.Frame(progress_frame, bg="#e94560", height=6)
        progress_pct = (self.current_question_index + 1) / len(self.current_quiz)
        progress_fill.place(relwidth=progress_pct, relheight=1)
        
        # Question text
        question_frame = tk.Frame(self.main_container, bg="#111827", pady=40,padx=20,
                                  highlightbackground="#00f5ff", highlightthickness=2)
        question_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(question_frame, text=question.text,
                font=("Helvetica", 20), fg="#ffffff", bg="#1a1a2e",
                wraplength=700, justify=tk.CENTER).pack(pady=(20, 40))
        
        # Answer options
        options_frame = tk.Frame(question_frame, bg="#1a1a2e")
        options_frame.pack()
        
        self.option_buttons: list[tk.Button] = []
        option_colors = ["#3498db", "#9b59b6", "#e67e22", "#1abc9c"]
        
        for i, option in enumerate(question.options):
            btn = tk.Button(options_frame,
                text=f"{chr(65+i)}. {option}",
                font=("Helvetica", 14, "bold"),
                bg="#1f2937",
                fg="#00f5ff",
                activebackground="#00f5ff",
                activeforeground="#000000",
                width=35,
                height=2,
                relief=tk.FLAT,
                cursor="hand2",
                bd=0,
                highlightthickness=1,
                highlightbackground="#00f5ff",
                command=lambda idx=i: self.submit_answer(idx))
            
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#00f5ff", fg="#000"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#1f2937", fg="#00f5ff"))

            btn.pack(pady=8)
            self.option_buttons.append(btn)
        
        # Start timer
        self.time_remaining = self.TIMER_DURATION
        self.question_start_time = time.time()
        self.update_timer()
    
    def update_timer(self):
        """Update the countdown timer."""
        if self.time_remaining > 0:
            # Color changes based on time
            if self.time_remaining > 15:
                color = "#4CAF50"  # Green
            elif self.time_remaining > 5:
                color = "#FF9800"  # Orange
            else:
                color = "#F44336"  # Red
            
            self.timer_label.configure(text=f"⏱️ {self.time_remaining}s", fg=color)
            self.time_remaining -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            # Time's up!
            self.timer_label.configure(text="⏱️ TIME'S UP!", fg="#F44336")
            self.submit_answer(None)  # No answer selected
    
    def submit_answer(self, selected_index: int | None):
        """Process the submitted answer."""
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None
        
        time_taken = time.time() - self.question_start_time
        question = self.current_quiz[self.current_question_index]
        
        # Record result
        result = QuizResult(question, selected_index, time_taken)
        self.quiz_results.append(result)
        
        # Visual feedback
        self.show_answer_feedback(result)
    
    def show_answer_feedback(self, result: QuizResult):
        """Show visual feedback for the answer."""
        question = result.question
        
        # Disable all buttons
        for btn in self.option_buttons:
            btn.configure(state=tk.DISABLED)
        
        # Highlight correct answer in green
        self.option_buttons[question.correct_index].configure(bg="#4CAF50")
        
        # If wrong answer was selected, highlight it in red
        if result.selected_index is not None and not result.is_correct:
            self.option_buttons[result.selected_index].configure(bg="#F44336")
        
        # Show feedback message
        if result.is_correct:
            msg = f"✅ Correct! +{result.points_earned} points"
            color = "#4CAF50"
        elif result.selected_index is None:
            msg = "⏰ Time's up! No points"
            color = "#FF9800"
        else:
            msg = f"❌ Wrong! The answer was {chr(65 + question.correct_index)}"
            color = "#F44336"
        
        feedback_label = tk.Label(self.main_container, text=msg,
                                 font=("Helvetica", 16, "bold"),
                                 fg=color, bg="#1a1a2e")
        feedback_label.pack(pady=10)
        
        # Continue button
        self.root.after(1500, self.next_question)
    
    def next_question(self):
        """Move to the next question or show results."""
        self.current_question_index += 1
        
        if self.current_question_index < len(self.current_quiz):
            self.show_question()
        else:
            self.show_results()
    
    def show_results(self):
        """Display the quiz results scorecard."""
        self.clear_screen()
        
        # Calculate stats
        total_points = sum(r.points_earned for r in self.quiz_results)
        correct_count = sum(1 for r in self.quiz_results if r.is_correct)
        
        # Update player stats
        self.player_stats.total_points += total_points
        self.player_stats.quizzes_completed += 1
        self.player_stats.correct_answers += correct_count
        self.player_stats.total_questions += len(self.quiz_results)
        
        # Check for achievements
        self.check_achievements(correct_count, total_points)
        
        # Header
        if correct_count == len(self.quiz_results):
            title = "🏆 PERFECT SCORE!"
            subtitle = "You're absolutely amazing!"
        elif correct_count >= len(self.quiz_results) * 0.8:
            title = "🌟 Excellent!"
            subtitle = "Great job, superstar!"
        elif correct_count >= len(self.quiz_results) * 0.6:
            title = "👍 Good Work!"
            subtitle = "Keep practicing!"
        else:
            title = "📚 Keep Learning!"
            subtitle = "Practice makes perfect!"
        
        self.create_header(self.main_container, title, subtitle)
        
        # Score summary
        summary_frame = tk.Frame(self.main_container, bg="#111827",
                         highlightbackground="#FFD700",
                         highlightthickness=2,
                         pady=20, padx=40)
        
        tk.Label(summary_frame, text=f"🏆 Points Earned: {total_points}",
                font=("Helvetica", 18, "bold"), fg="#FFD700", bg="#16213e").pack()
        tk.Label(summary_frame, text=f"✅ Correct: {correct_count}/{len(self.quiz_results)}",
                font=("Helvetica", 14), fg="#4CAF50", bg="#16213e").pack(pady=5)
        
        
        # Buttons
        btn_frame = tk.Frame(self.main_container, bg="#1a1a2e")
        btn_frame.pack(side=tk.BOTTOM,fill=tk.X, pady=15)
        
        tk.Button(btn_frame, text="🎯 Play Again", font=("Helvetica", 14, "bold"),
                 bg="#00f5ff", fg="white", width=15, cursor="hand2",activebackground="#00c4cc",bd=0,
                 relief=tk.FLAT, command=self.show_difficulty_select).pack(side=tk.LEFT, padx=50,pady=100)
        
        tk.Button(btn_frame, text="🏠 Home", font=("Helvetica", 14, "bold"),
                 bg="#000000", fg="white", width=15, cursor="hand2",activebackground="#00c4cc",bd=0,
                 relief=tk.FLAT, command=self.show_home_screen).pack(side=tk.LEFT, padx=50,pady=100)
        
        # Scrollable results
        canvas_frame = tk.Frame(self.main_container, bg="#1a1a2e")
        canvas_frame.pack(fill=tk.BOTH, expand=False, padx=20, pady=10)
        canvas_frame.configure(height=300)
        
        canvas = tk.Canvas(canvas_frame, bg="#1a1a2e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=canvas.yview)
        results_inner = tk.Frame(canvas, bg="#1a1a2e")
        
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        canvas.create_window((0, 0), window=results_inner, anchor=tk.NW)
        
        # Results list
        for i, result in enumerate(self.quiz_results):
            q = result.question
            is_correct = result.is_correct
            
            row_bg = "#1e3a1e" if is_correct else "#3a1e1e"
            row = tk.Frame(results_inner, bg=row_bg, pady=10, padx=15)
            row.pack(fill=tk.X, pady=2, padx=10)
            
            # Status icon
            icon = "✅" if is_correct else "❌"
            tk.Label(row, text=icon, font=("Helvetica", 16), bg=row_bg).pack(side=tk.LEFT)
            
            # Question text (truncated)
            q_text = q.text[:50] + "..." if len(q.text) > 50 else q.text
            tk.Label(row, text=q_text, font=("Helvetica", 11),
                    fg="#ffffff", bg=row_bg, anchor=tk.W).pack(side=tk.LEFT, padx=10)
            
            # Points
            pts_text = f"+{result.points_earned}" if result.points_earned > 0 else "0"
            pts_color = "#FFD700" if result.points_earned > 0 else "#888888"
            tk.Label(row, text=pts_text, font=("Helvetica", 12, "bold"),
                    fg=pts_color, bg=row_bg).pack(side=tk.RIGHT)
            
            # Correct answer if wrong
            if not is_correct:
                correct_opt = q.options[q.correct_index]
                tk.Label(row, text=f"Answer: {correct_opt}",
                        font=("Helvetica", 10), fg="#888888",
                        bg=row_bg).pack(side=tk.RIGHT, padx=20)
        
        results_inner.update_idletasks()
        canvas.configure(height=300)
    
    def check_achievements(self, correct_count: int, points: int):
        """Check and award achievements."""
        achievements = self.player_stats.achievements
        
        if correct_count == len(self.quiz_results) and "Perfect Quiz" not in achievements:
            achievements.append("Perfect Quiz")
            messagebox.showinfo("🏆 Achievement Unlocked!", "Perfect Quiz - Got all answers correct!")
        
        if self.player_stats.total_points >= 100 and "Century" not in achievements:
            achievements.append("Century")
            messagebox.showinfo("🏆 Achievement Unlocked!", "Century - Reached 100 points!")
        
        if self.player_stats.quizzes_completed >= 5 and "Quiz Enthusiast" not in achievements:
            achievements.append("Quiz Enthusiast")
            messagebox.showinfo("🏆 Achievement Unlocked!", "Quiz Enthusiast - Completed 5 quizzes!")
    
    def show_stats_screen(self):
        """Display player statistics."""
        self.clear_screen()
        
        rank_name, rank_emoji = self.player_stats.get_rank()
        self.create_header(self.main_container, f"{rank_emoji} {rank_name}",
                          "Your Quiz Statistics")
        
        stats_frame = tk.Frame(self.main_container, bg="#1a1a2e", pady=10)
        stats_frame.pack(expand=True,fill=tk.BOTH)
        
        stats = [
            ("🏆 Total Points", self.player_stats.total_points),
            ("📝 Quizzes Completed", self.player_stats.quizzes_completed),
            ("✅ Correct Answers", self.player_stats.correct_answers),
            ("📊 Total Questions", self.player_stats.total_questions),
            ("🎯 Accuracy", f"{self.player_stats.accuracy:.1f}%"),
        ]
        
        for label, value in stats:
            row = tk.Frame(stats_frame, bg="#16213e", pady=15, padx=40)
            row.pack(fill=tk.X, pady=5, padx=50)
            
            tk.Label(row, text=label, font=("Helvetica", 14),
                    fg="#ffffff", bg="#16213e").pack(side=tk.LEFT)
            tk.Label(row, text=str(value), font=("Helvetica", 18, "bold"),
                    fg="#00d4ff", bg="#16213e").pack(side=tk.RIGHT)
        
        # Achievements
        if self.player_stats.achievements:
            tk.Label(stats_frame, text="🏅 Achievements",
                    font=("Helvetica", 16, "bold"), fg="#FFD700",
                    bg="#1a1a2e").pack(pady=(30, 10))
            
            for achievement in self.player_stats.achievements:
                tk.Label(stats_frame, text=f"⭐ {achievement}",
                        font=("Helvetica", 12), fg="#ffffff",
                        bg="#1a1a2e").pack()
        
        tk.Button(stats_frame, text="← Back to Menu",
                 font=("Helvetica", 12), bg="#333333", fg="white",
                 cursor="hand2", relief=tk.FLAT,
                 command=self.show_home_screen).pack(pady=30)
    
    def show_create_question(self):
        """Display the question creation form."""
        self.clear_screen()
        
        self.create_header(self.main_container, "📝 Create Question",
                          "Add your own quiz question!")
        
        form_frame = tk.Frame(self.main_container, bg="#1a1a2e", pady=20)
        form_frame.pack(fill=tk.BOTH, expand=True, padx=50)
        
        # Question text
        tk.Label(form_frame, text="Question:", font=("Helvetica", 12),
                fg="#ffffff", bg="#1a1a2e").pack(anchor=tk.W)
        question_entry = tk.Entry(form_frame, font=("Helvetica", 12), width=60)
        question_entry.pack(fill=tk.X, pady=(5, 15))
        
        # Options
        option_entries = []
        for i in range(4):
            tk.Label(form_frame, text=f"Option {chr(65+i)}:",
                    font=("Helvetica", 12), fg="#ffffff", bg="#1a1a2e").pack(anchor=tk.W)
            entry = tk.Entry(form_frame, font=("Helvetica", 12), width=60)
            entry.pack(fill=tk.X, pady=(5, 10))
            option_entries.append(entry)
        
        # Correct answer
        tk.Label(form_frame, text="Correct Answer (A/B/C/D):",
                font=("Helvetica", 12), fg="#ffffff", bg="#1a1a2e").pack(anchor=tk.W)
        correct_entry = tk.Entry(form_frame, font=("Helvetica", 12), width=10)
        correct_entry.pack(anchor=tk.W, pady=(5, 15))
        
        # Difficulty
        tk.Label(form_frame, text="Difficulty:",
                font=("Helvetica", 12), fg="#ffffff", bg="#1a1a2e").pack(anchor=tk.W)
        difficulty_var = tk.StringVar(value="EASY")
        diff_frame = tk.Frame(form_frame, bg="#1a1a2e")
        diff_frame.pack(anchor=tk.W, pady=(5, 15))
        
        for diff in Difficulty:
            tk.Radiobutton(diff_frame, text=f"{diff.emoji} {diff.label}",
                          variable=difficulty_var, value=diff.name,
                          font=("Helvetica", 11), fg="#ffffff", bg="#1a1a2e",
                          selectcolor="#333333",
                          activebackground="#1a1a2e").pack(side=tk.LEFT, padx=10)
        
        # Category
        tk.Label(form_frame, text="Category:",
                font=("Helvetica", 12), fg="#ffffff", bg="#1a1a2e").pack(anchor=tk.W)
        category_entry = tk.Entry(form_frame, font=("Helvetica", 12), width=30)
        category_entry.insert(0, "General")
        category_entry.pack(anchor=tk.W, pady=(5, 20))
        
        def save_question():
            text = question_entry.get().strip()
            options = [e.get().strip() for e in option_entries]
            correct = correct_entry.get().strip().upper()
            category = category_entry.get().strip() or "General"
            
            if not text or not all(options):
                messagebox.showerror("Error", "Please fill in all fields!")
                return
            
            if correct not in "ABCD":
                messagebox.showerror("Error", "Correct answer must be A, B, C, or D!")
                return
            
            correct_index = ord(correct) - ord("A")
            difficulty = Difficulty[difficulty_var.get()]
            
            question = Question(text, options, correct_index, difficulty, category)
            self.question_bank.add_question(question)
            
            messagebox.showinfo("Success", "Question added successfully! 🎉")
            self.show_home_screen()
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg="#1a1a2e")
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="💾 Save Question",
                 font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white",
                 cursor="hand2", relief=tk.FLAT,
                 command=save_question).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="← Cancel",
                 font=("Helvetica", 12), bg="#666666", fg="white",
                 cursor="hand2", relief=tk.FLAT,
                 command=self.show_home_screen).pack(side=tk.LEFT, padx=10)


def main():
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
