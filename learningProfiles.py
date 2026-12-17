# Learning Mode (Part 3, step 5) - testing with low / medium / high knowledge players
#
# Run it with: python learningProfiles.py
#
# What it does:
#   1. Runs one full session for each profile (Low, Medium, High) and prints the whole
#      thing, so we can screenshot the pre-quiz, game, post-quiz and report.
#      These get saved to learning_results/profiles/ (JSON + PNG chart).
#   2. Runs a bunch more sessions per profile (different seeds) without saving,
#      and prints a table with the averages.
#   3. Checks that the questions, scoring, recommendations and report all work
#      and prints PASS or FAIL for each check.
#
# How the fake players work: each profile has a knowledge level, which is just the
# chance it answers a question right. They use the same level for the quizzes AND
# for the in-game questions. They don't actually learn anything during the game, so
# the pre/post change should be around 0 on average. That's kind of the point: it
# shows the report doesn't make up an improvement that isn't there.
#
# The fake players play the real game (GameState from game.py) with a simple strategy:
# every round answer the sustainability question, send whatever supplies they have
# to the building that needs them most, then advance. We use the same seed for every
# profile so they all get the same campus events and demand, which keeps it fair.
#
# The knowledge levels are game assumptions we picked, not real data.

import contextlib
import io
import json
import os
import random
import statistics
from collections import Counter

import learning
import quizBank
from game import GameState

PROFILES = {"Low": 0.3, "Medium": 0.6, "High": 0.9}  # chance of answering a question right
PROFILE_FOLDER = os.path.join(learning.RESULTS_FOLDER, "profiles")
DEMO_SEED = 1     # seed for the one full session per profile that we screenshot
BATCH_RUNS = 100  # extra sessions per profile for the averages (with only 30 the averages jumped around too much)


def answer_with_knowledge(question, knowledge, rng):
    """Picks the right answer with probability = knowledge, otherwise a random wrong one."""
    if rng.random() < knowledge:
        return question["choices"][question["answer"]]
    wrong = [c for i, c in enumerate(question["choices"]) if i != question["answer"]]
    return rng.choice(wrong)


def quiz_answerer(knowledge, rng):
    """Makes an answer function that run_quiz() can use instead of the keyboard."""
    def answer(question, number, total):
        return answer_with_knowledge(question, knowledge, rng)
    return answer


def neediest_delivery(game):
    """Everything in the inventory goes to the building with the lowest points (1 stop)."""
    supplies = {r: amount for r, amount in game.inventory.items() if amount > 0}
    if not supplies:
        return {}
    neediest = min(game.buildings.values(), key=lambda b: b.points)
    return {neediest.name: supplies}


def auto_play(knowledge, rng, seed):
    """Plays the real game automatically and returns the finished GameState.

    This takes the place of main.gamePlay() since a fake player can't type.
    For the question part we do the same thing trivia_menu() in main.py does:
    check the answer, and add the reward to the inventory if it's right.
    """
    game = GameState(seed=seed)
    while not game.game_over():
        question = game.question_bank.next_question()
        if question is not None:
            chosen = answer_with_knowledge(question, knowledge, rng)
            correct, reward = game.question_bank.check(question["id"], chosen)
            game.question_answered = True
            if correct:
                resource, amount = reward
                game.inventory[resource] += amount

        # if the delivery doesn't work (like not enough money for the route) just advance without it
        if not game.advanceRound(neediest_delivery(game)):
            game.advanceRound({})
    return game


def run_profile(name, knowledge, seed, save_folder=None, quiet=True):
    """One full Learning Mode session for a fake player. Returns the LearningSession."""
    rng = random.Random(seed)
    session = learning.LearningSession(name, quiz_answerer(knowledge, rng))
    play = lambda: auto_play(knowledge, rng, seed)

    if quiet:
        # hide all the printing for the batch runs, otherwise it's thousands of lines
        with contextlib.redirect_stdout(io.StringIO()):
            session.saved_path = session.run(play, save_folder)
    else:
        session.saved_path = session.run(play, save_folder)
    return session


def run_batch(runs=BATCH_RUNS):
    """runs sessions per profile (seeds 1..runs), nothing saved. Returns {profile: [sessions]}."""
    return {name: [run_profile(name, k, seed) for seed in range(1, runs + 1)]
            for name, k in PROFILES.items()}


def summary_table(batch):
    """Averages for each profile, as a printable string."""
    lines = [f"{'Profile':<8}{'Runs':>5}{'Pre %':>8}{'Post %':>8}{'Change':>8}"
             f"{'Campus %':>10}  {'Most common AI decision':<26}Most common weak topic",
             "-" * 100]
    for name, sessions in batch.items():
        pre = [learning.score(s.pre_records)["percent"] for s in sessions]
        post = [learning.score(s.post_records)["percent"] for s in sessions]
        change = [b - a for a, b in zip(pre, post)]
        campus = [s.game_summary["campus_score"] for s in sessions]
        decision, count = Counter(s.recommendation["decision"] for s in sessions).most_common(1)[0]
        topic, topic_count = Counter(s.recommendation["weakest_topic"] for s in sessions).most_common(1)[0]
        lines.append(f"{name:<8}{len(sessions):>5}{statistics.mean(pre):>8.1f}{statistics.mean(post):>8.1f}"
                     f"{statistics.mean(change):>+8.1f}{statistics.mean(campus):>10.1f}  "
                     f"{decision + f' ({count}/{len(sessions)})':<26}{topic} ({topic_count}/{len(sessions)})")
    return "\n".join(lines)


def check_session(session):
    """Checks for a single session. Returns a list of (check name, passed)."""
    checks = []
    pre, post = session.pre_records, session.post_records

    # questions: right number, same topics in both quizzes
    checks.append(("quizzes have 5-10 questions each",
                   5 <= len(pre) <= 10 and 5 <= len(post) <= 10))
    checks.append(("pre and post cover the same topics",
                   [r["topic"] for r in pre] == [r["topic"] for r in post]))

    # scoring: count it again by hand from the answers and compare
    for label, records, quiz in (("pre", pre, quizBank.PRE_QUIZ), ("post", post, quizBank.POST_QUIZ)):
        by_hand = sum(r["chosen"] == q["choices"][q["answer"]].lower() for r, q in zip(records, quiz))
        checks.append((f"{label}-quiz score matches the answers", learning.score(records)["correct"] == by_hand))

    # recommendation: if it says "review" and the player missed something, the topic
    # it picks should be one they actually missed
    rec = session.recommendation
    missed_topics = {r["topic"] for r in pre + post if not r["correct"]}
    if rec["decision"] == "review" and missed_topics:
        checks.append(("recommended topic is one the player missed", rec["weakest_topic"] in missed_topics))

    # game data actually made it into the session
    checks.append(("game finished and was recorded", session.game_summary.get("finished") is True))
    return checks


def check_batch(batch):
    """Checks across the profiles (low vs medium vs high)."""
    def mean_pre(name):
        return statistics.mean(learning.score(s.pre_records)["percent"] for s in batch[name])

    def mean_weakest(name):
        return statistics.mean(s.recommendation["weakest_probability"] for s in batch[name])

    messages = {s.recommendation["message"] for sessions in batch.values() for s in sessions}
    return [
        ("average pre score goes Low < Medium < High", mean_pre("Low") < mean_pre("Medium") < mean_pre("High")),
        ("AI is less sure about Low players than High players", mean_weakest("Low") < mean_weakest("High")),
        ("AI gives different advice in different situations", len(messages) > 1),
    ]


def check_saved_files(path):
    """The report files exist and the saved scores match the saved answers."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    pre_ok = data["pre_score"]["correct"] == sum(r["correct"] for r in data["pre_records"])
    post_ok = data["post_score"]["correct"] == sum(r["correct"] for r in data["post_records"])
    return [
        ("JSON saved scores match saved answers", pre_ok and post_ok),
        ("PNG chart was saved", bool(data.get("chart_file")) and os.path.exists(data["chart_file"])),
    ]


def print_checks(title, checks):
    print(f"\n{title}")
    for name, passed in checks:
        print(f"  [{'PASS' if passed else 'FAIL'}] {name}")
    return all(passed for _, passed in checks)


if __name__ == "__main__":
    all_ok = True

    # 1) one full session per profile, printed and saved (these are for the screenshots)
    for name, knowledge in PROFILES.items():
        print("\n" + "#" * 60)
        print(f"  SIMULATED PLAYER: {name} knowledge (answers right {knowledge:.0%} of the time)")
        print("#" * 60)
        session = run_profile(name, knowledge, DEMO_SEED, save_folder=PROFILE_FOLDER, quiet=False)
        all_ok &= print_checks(f"Checks for {name}:",
                               check_session(session) + check_saved_files(session.saved_path))

    # 2) more runs for the averages
    print("\n" + "#" * 60)
    print(f"  {BATCH_RUNS} RUNS PER PROFILE (seeds 1-{BATCH_RUNS}, same seeds for every profile)")
    print("#" * 60)
    batch = run_batch()
    print(summary_table(batch))
    print("\nThe simulated players don't learn during the game, so the average change should be")
    print("close to 0. A pre/post difference is just a score difference, not proof of learning.")

    # 3) checks across all the runs
    every_session_ok = all(passed for sessions in batch.values() for s in sessions
                           for _, passed in check_session(s))
    all_ok &= print_checks("Checks across all runs:",
                           check_batch(batch) + [("every batch session passes its own checks", every_session_ok)])

    print("\nALL CHECKS PASSED" if all_ok else "\nSOME CHECKS FAILED")
