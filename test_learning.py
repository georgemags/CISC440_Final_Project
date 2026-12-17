# Tests for Learning Mode (Part 3)
# Run with: python -m unittest test_learning -v

import json
import os
import random
import tempfile
import unittest

import quizBank
import learning
import learningBayes
import learningChart
import learningProfiles
from game import GameState


# ----- fake players (these answer instead of the keyboard) -----
def always_right(question, number, total):
    return question["choices"][question["answer"]]


def always_wrong(question, number, total):
    # just pick the first choice that isn't the right one
    wrong = [c for i, c in enumerate(question["choices"]) if i != question["answer"]]
    return wrong[0]


def wrong_on(topics):
    """Gets everything right except the topics we pass in."""
    def answer(question, number, total):
        if question["topic"] in topics:
            return always_wrong(question, number, total)
        return always_right(question, number, total)
    return answer


def records_for(get_answer):
    """Both quizzes answered by the same fake player."""
    return (learning.run_quiz("PRE", quizBank.PRE_QUIZ, get_answer)
            + learning.run_quiz("POST", quizBank.POST_QUIZ, get_answer))


class TestQuizzes(unittest.TestCase):

    def test_quiz_sizes_and_topics_match(self):
        # step 2 says 5-10 questions each and the same learning objectives in both
        self.assertTrue(5 <= len(quizBank.PRE_QUIZ) <= 10)
        self.assertTrue(5 <= len(quizBank.POST_QUIZ) <= 10)
        pre_topics = [q["topic"] for q in quizBank.PRE_QUIZ]
        post_topics = [q["topic"] for q in quizBank.POST_QUIZ]
        self.assertEqual(pre_topics, post_topics)
        self.assertGreaterEqual(len(set(pre_topics)), 5)

    def test_questions_are_well_formed(self):
        ids = set()
        for q in quizBank.PRE_QUIZ + quizBank.POST_QUIZ:
            self.assertNotIn(q["id"], ids)
            ids.add(q["id"])
            self.assertIn(q["kind"], ("tf", "mc"))
            self.assertTrue(0 <= q["answer"] < len(q["choices"]))

    def test_quiz_topics_exist_in_game(self):
        # every quiz topic needs an in-game question, otherwise playing can't help with it
        game_topics = set(learningBayes.in_game_questions())
        for q in quizBank.PRE_QUIZ:
            self.assertIn(q["topic"], game_topics)


class TestScoring(unittest.TestCase):

    def test_score_from_real_answers(self):
        records = learning.run_quiz("PRE", quizBank.PRE_QUIZ, wrong_on({"Water", "Energy"}))
        s = learning.score(records)
        self.assertEqual(s["total"], 8)
        self.assertEqual(s["correct"], 6)
        self.assertAlmostEqual(s["percent"], 75.0)
        self.assertEqual(s["by_topic"]["Water"], {"correct": 0, "total": 1})
        self.assertEqual(s["by_topic"]["Food"], {"correct": 1, "total": 1})

    def test_records_keep_the_actual_response(self):
        records = learning.run_quiz("POST", quizBank.POST_QUIZ, always_wrong)
        self.assertEqual(records[0]["chosen"], "a")  # the answer is D so always_wrong picks A
        self.assertFalse(records[0]["correct"])

    def test_empty_quiz_does_not_divide_by_zero(self):
        self.assertEqual(learning.score([])["percent"], 0.0)


class TestBayesianRecommendation(unittest.TestCase):

    def test_evidence_updates_mastery(self):
        topic = [r for r in records_for(always_right) if r["topic"] == "Water"]
        missed = [r for r in records_for(always_wrong) if r["topic"] == "Water"]
        self.assertGreater(learningBayes.mastery_probability(topic),
                           learningBayes.mastery_probability(missed))

    def test_mc_correct_is_stronger_evidence_than_tf_correct(self):
        tf = [{"id": "a", "kind": "tf", "correct": True}]
        mc = [{"id": "a", "kind": "mc", "correct": True}]
        self.assertGreater(learningBayes.mastery_probability(mc),
                           learningBayes.mastery_probability(tf))

    def test_situation_1_weak_player_gets_review(self):
        rec = learningBayes.recommend(records_for(always_wrong))
        self.assertEqual(rec["decision"], "review")
        self.assertLess(rec["weakest_probability"], learningBayes.MASTERED)

    def test_situation_2_strong_player_gets_challenge(self):
        rec = learningBayes.recommend(records_for(always_right))
        self.assertEqual(rec["decision"], "challenge")

    def test_different_weak_topics_give_different_recommendations(self):
        water = learningBayes.recommend(records_for(wrong_on({"Water"})))
        recycling = learningBayes.recommend(records_for(wrong_on({"Recycling"})))
        self.assertEqual(water["weakest_topic"], "Water")
        self.assertEqual(recycling["weakest_topic"], "Recycling")
        self.assertNotEqual(water["message"], recycling["message"])

    def test_game_evidence_changes_estimate_and_advice(self):
        # same quiz answers both times, the only difference is if they got to the Water question in the game
        records = records_for(wrong_on({"Water"}))
        saw_water = {"ingame_questions_answered": [6]}   # id 6 is the Water question in questionBank.py
        missed_water = {"ingame_questions_answered": [1, 2]}
        p_saw = learningBayes.estimate_topics(records, saw_water)["Water"]
        p_missed = learningBayes.estimate_topics(records, missed_water)["Water"]
        self.assertGreater(p_saw, p_missed)

        msg_saw = learningBayes.recommend(records, saw_water)["message"]
        msg_missed = learningBayes.recommend(records, missed_water)["message"]
        self.assertIn("You reached", msg_saw)
        self.assertIn("never reached", msg_missed)


class TestChart(unittest.TestCase):

    def setUp(self):
        self.pre = learning.score(learning.run_quiz("PRE", quizBank.PRE_QUIZ, wrong_on({"Water"})))
        self.post = learning.score(learning.run_quiz("POST", quizBank.POST_QUIZ, always_right))

    def test_rows_come_from_real_scores(self):
        rows = learningChart.chart_rows(self.pre, self.post)
        self.assertEqual(rows[0], ("Overall", 87.5, 100.0))
        water = [r for r in rows if r[0] == "Water"][0]
        self.assertEqual(water, ("Water", 0.0, 100.0))
        self.assertEqual(len(rows), 1 + len(quizBank.PRE_QUIZ))

    def test_text_chart_bar_lengths(self):
        text = learningChart.text_chart(self.pre, self.post, width=20)
        self.assertIn("Pre  |" + " " * 20 + "|   0.0%", text)  # Water pre should be an empty bar
        self.assertIn("Post |" + "#" * 20 + "| 100.0%", text)
        text.encode("ascii")  # has to print on a Windows console

    def test_png_is_saved(self):
        with tempfile.TemporaryDirectory() as folder:
            path = learningChart.save_png(self.pre, self.post, os.path.join(folder, "c.png"), "T")
            self.assertTrue(os.path.getsize(path) > 0)


class TestFullSession(unittest.TestCase):

    def test_session_with_real_game_state(self):
        # pretend to be main.gamePlay(), but give back a real GameState after playing it
        def play_game():
            game = GameState(seed=7)
            game.question_bank.answered = {1, 2, 3}  # like the player answered 3 in-game questions
            while not game.game_over():
                game.advanceRound({})
            return game

        with tempfile.TemporaryDirectory() as folder:
            session = learning.LearningSession("Test Player", wrong_on({"Recycling"}))
            path = session.run(play_game, save_folder=folder)
            with open(path, encoding="utf-8") as f:
                saved = json.load(f)

        self.assertEqual(saved["pre_score"]["correct"], 7)
        self.assertEqual(saved["post_score"]["correct"], 7)
        self.assertAlmostEqual(saved["change_points"], 0.0)
        self.assertEqual(len(saved["pre_records"]), 8)
        self.assertTrue(saved["game_summary"]["finished"])
        self.assertEqual(saved["recommendation"]["weakest_topic"], "Recycling")
        self.assertTrue(os.path.basename(path).startswith("Test_Player_"))
        self.assertTrue(saved["chart_file"].endswith(".png"))

    def test_session_without_game_data(self):
        with tempfile.TemporaryDirectory() as folder:
            session = learning.LearningSession("p", always_right)
            session.run(lambda: None, save_folder=folder)
        self.assertIn("note", session.game_summary)
        self.assertEqual(session.recommendation["decision"], "challenge")

    def test_nothing_saved_when_folder_is_none(self):
        session = learning.LearningSession("p", always_right)
        self.assertIsNone(session.run(lambda: None, save_folder=None))


class TestProfiles(unittest.TestCase):
    # step 5: low / medium / high knowledge players

    def test_knowledge_level_controls_how_often_they_are_right(self):
        rng = random.Random(0)
        question = quizBank.POST_QUIZ[0]
        right = question["choices"][question["answer"]]
        hits = sum(learningProfiles.answer_with_knowledge(question, 0.9, rng) == right for _ in range(1000))
        self.assertTrue(850 < hits < 950)

    def test_auto_play_finishes_the_real_game(self):
        game = learningProfiles.auto_play(1.0, random.Random(0), seed=3)
        self.assertTrue(game.game_over())
        self.assertEqual(len(game.question_bank.answered), 10)  # one question every round

    def test_same_seed_gives_the_same_session(self):
        a = learningProfiles.run_profile("High", 0.9, seed=5)
        b = learningProfiles.run_profile("High", 0.9, seed=5)
        self.assertEqual(a.pre_records, b.pre_records)
        self.assertEqual(a.game_summary, b.game_summary)

    def test_every_profile_passes_its_checks(self):
        batch = learningProfiles.run_batch(runs=10)
        for sessions in batch.values():
            for s in sessions:
                for name, passed in learningProfiles.check_session(s):
                    self.assertTrue(passed, name)
        for name, passed in learningProfiles.check_batch(batch):
            self.assertTrue(passed, name)


if __name__ == "__main__":
    unittest.main()
