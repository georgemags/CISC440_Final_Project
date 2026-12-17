# Learning Mode (Part 3)
# Order: pre-quiz -> play the game -> post-quiz -> learning report
#
# We didn't copy the game in here. main.py hands us its gamePlay function
# (learning.run_learning_mode(gamePlay)) and we just call it in between the quizzes,
# so Learning Mode plays the same game as Parts 1 and 2.
# We don't import main.py in this file because main.py already imports learning,
# and importing both ways gives a circular import error.
#
# Each session gets saved as a JSON file in learning_results/ (every answer, the total
# and topic scores, a summary of the game, and what the AI recommended), plus a PNG chart.

import json
import os
import re
from datetime import datetime

import quizBank
import learningBayes
import learningChart

RESULTS_FOLDER = "learning_results"


# ----- asking the questions -----
def keyboard_answer(question, number, total):
    """Shows one question to a real player and returns their answer (lowercase)."""
    print(f"\nQuestion {number}/{total}   (Topic: {question['topic']})")
    print(question["header"])
    print(question["options"])

    valid = [c.lower() for c in question["choices"]]
    while True:
        answer = input("Your answer: ").strip().lower()
        # let people type t/f instead of the whole word
        if question["kind"] == "tf" and answer in ("t", "f"):
            answer = "true" if answer == "t" else "false"
        if answer in valid:
            return answer
        # we don't allow skipping because a skipped question can't be scored
        print(f"Please enter one of: {', '.join(question['choices'])}")


def run_quiz(title, questions, get_answer=keyboard_answer):
    """Runs a quiz and returns a list with one record per question.

    get_answer is a parameter so we can swap the keyboard out for a fake player
    (tests and the low/medium/high profiles in learningProfiles.py). That way the
    scoring code we test is the same code real players go through.

    We don't show the right answers during the quiz. If the pre-quiz showed them
    we'd basically be teaching the answers before measuring. The feedback shows up
    in the report at the end instead.
    """
    print("\n" + "=" * 60)
    print(title.center(60))
    print("=" * 60)

    records = []
    for number, q in enumerate(questions, start=1):
        chosen = get_answer(q, number, len(questions)).strip().lower()
        right = q["choices"][q["answer"]].lower()
        records.append({
            "id": q["id"],
            "topic": q["topic"],
            "kind": q["kind"],
            "chosen": chosen,
            "correct_answer": right,
            "correct": chosen == right,
            "feedback": q["feedback"],
        })
    return records


# ----- scoring -----
# All the scores come from the records, nothing is hard coded.
def score(records):
    """Total score and score per topic for one quiz."""
    correct = sum(r["correct"] for r in records)
    total = len(records)

    by_topic = {}
    for r in records:
        topic = by_topic.setdefault(r["topic"], {"correct": 0, "total": 0})
        topic["total"] += 1
        topic["correct"] += r["correct"]  # True adds 1, False adds 0

    return {
        "correct": correct,
        "total": total,
        "percent": 100 * correct / total if total else 0.0,
        "by_topic": by_topic,
    }


# ----- game data -----
def summarize_game(game):
    """Grabs the stuff we need from the GameState after the game is over.

    If gamePlay() didn't give us a game back (returns None) we just write a note.
    The Bayes part still works then, it just doesn't get the "practiced" evidence.
    """
    if game is None:
        return {"note": "gamePlay() did not return a GameState, so no game data was recorded."}

    return {
        "rounds_played": game.round - 1,
        "final_budget": game.budget,
        "campus_score": game.campus_score(),
        "won": game.has_won() if game.game_over() else False,
        "finished": game.game_over(),
        # ids of the in-game sustainability questions they answered (from questionBank.py)
        "ingame_questions_answered": sorted(game.question_bank.answered),
    }


# ----- one player's session -----
class LearningSession:
    def __init__(self, player_name, get_answer=keyboard_answer):
        self.player_name = player_name
        self.get_answer = get_answer
        self.started_at = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.pre_records = []
        self.post_records = []
        self.game_summary = {}
        self.pre_game_hint = None
        self.recommendation = None

    def run(self, play_game, save_folder=RESULTS_FOLDER):
        """Does the whole thing: pre-quiz, game, post-quiz, report, then saves.

        Returns the path of the saved JSON. If save_folder is None nothing gets saved
        (we use that for the big batches of simulated players so we don't make 100 files).
        """
        self.pre_records = run_quiz("PRE-QUIZ", quizBank.PRE_QUIZ, self.get_answer)

        # First time we use the AI: only the pre-quiz answers so far, so it can tell
        # the player what to look out for in the game.
        self.pre_game_hint = learningBayes.recommend(self.pre_records)
        print("\n" + "-" * 60)
        print("Before you play (Bayesian estimate from your pre-quiz):")
        print(self.pre_game_hint["message"])
        print("-" * 60)

        print("\nNow play the game. Use 'Sustainability Question' each round to practice.")
        game = play_game()
        self.game_summary = summarize_game(game)

        self.post_records = run_quiz("POST-QUIZ", quizBank.POST_QUIZ, self.get_answer)

        # Second time: now it has both quizzes and the game, so the estimate gets updated.
        self.recommendation = learningBayes.recommend(
            self.pre_records + self.post_records, self.game_summary)

        self.show_report()
        if save_folder is None:
            return None
        return self.save(save_folder)

    def show_report(self):
        pre = score(self.pre_records)
        post = score(self.post_records)
        change = post["percent"] - pre["percent"]

        print("\n" + "=" * 60)
        print("LEARNING REPORT".center(60))
        print("=" * 60)
        print(f"Player:    {self.player_name}")
        print(f"Pre-quiz:  {pre['correct']}/{pre['total']} ({pre['percent']:.1f}%)")
        print(f"Post-quiz: {post['correct']}/{post['total']} ({post['percent']:.1f}%)")
        print(f"Change:    {change:+.1f} percentage points")
        print("Note: this is a score difference, not proof that the game caused learning.")

        print(f"\n{'Topic':<44}{'Pre':<6}{'Post':<6}{'Mastery':>8}")
        print("-" * 64)
        estimates = self.recommendation["estimates"]
        for topic in pre["by_topic"]:
            p = pre["by_topic"][topic]
            q = post["by_topic"].get(topic, {"correct": 0, "total": 0})
            pre_text = f"{p['correct']}/{p['total']}"
            post_text = f"{q['correct']}/{q['total']}"
            print(f"{topic:<44}{pre_text:<6}{post_text:<6}{estimates[topic]:>8.0%}")

        # the chart for step 4 (text version here, the PNG gets made in save())
        print("\n" + learningChart.text_chart(pre, post))

        if "campus_score" in self.game_summary:
            g = self.game_summary
            score_text = "N/A" if g["campus_score"] is None else f"{g['campus_score']:.1f}%"
            print(f"\nGame: {g['rounds_played']} rounds, campus score {score_text}, "
                  f"{len(g['ingame_questions_answered'])} sustainability questions answered.")

        print("\nAI RECOMMENDATION (Bayesian network, updated with your answers and game):")
        print(self.recommendation["message"])
        print("=" * 60)

    def to_dict(self):
        return {
            "player": self.player_name,
            "started_at": self.started_at,
            "pre_records": self.pre_records,
            "post_records": self.post_records,
            "pre_score": score(self.pre_records),
            "post_score": score(self.post_records),
            "change_points": score(self.post_records)["percent"] - score(self.pre_records)["percent"],
            "game_summary": self.game_summary,
            "pre_game_hint": self.pre_game_hint,
            "recommendation": self.recommendation,
        }

    def save(self, folder=RESULTS_FOLDER):
        os.makedirs(folder, exist_ok=True)
        # clean up the name so something like "Ann/B" doesn't turn into a folder
        safe_name = re.sub(r"[^A-Za-z0-9_-]", "_", self.player_name) or "player"
        base = os.path.join(folder, f"{safe_name}_{self.started_at}")
        path = base + ".json"

        data = self.to_dict()
        # the PNG has the same name as the JSON so it's easy to tell which goes with which
        data["chart_file"] = learningChart.save_png(
            data["pre_score"], data["post_score"], base + ".png", self.player_name)

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"\nResults saved to {path}")
        if data["chart_file"]:
            print(f"Chart saved to {data['chart_file']}")
        return path


def run_learning_mode(play_game):
    """What main.py calls: learning.run_learning_mode(gamePlay)"""
    print("\n" + "=" * 60)
    print("LEARNING MODE".center(60))
    print("=" * 60)
    print("1. Pre-quiz   2. Play the game   3. Post-quiz   4. Learning report")
    name = input("\nEnter your name (used to save your results): ").strip() or "player"
    LearningSession(name).run(play_game)


# To test the quizzes and report without going through main.py: python learning.py
# (there's no real game here so the report won't have game info)
if __name__ == "__main__":
    def stand_in_game():
        print("\n(The real game runs here when started from main.py.)\n")
        return None

    run_learning_mode(stand_in_game)
