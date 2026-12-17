# Learning Mode (Part 3, step 3) - the AI learning feature
#
# We reused our Exam 3 technique, the Bayesian network from the course file bayesian.py.
# What we use from it: BayesNet, BayesNet.add, and BayesNet.ask (exact inference by
# enumeration). We didn't write a new algorithm, we just made a small network for
# learning and give it the player's real answers as evidence.
#
# The network (we make one for each topic):
#
#     Practiced ---> Mastery ---> Answer_pre    (one node for each quiz question
#                           \---> Answer_post    in that topic)
#
#   Mastery   = hidden, does the player actually know this topic?
#   Answer_*  = what we observe, did they get that question right?
#   Practiced = from the game, did they get to that topic's in-game question?
#               (comes from GameState.question_bank.answered)
#
# How it decides: we get P(Mastery | evidence) for every topic and then recommend
# the weakest one with something to do about it in the game. If every topic is
# already mastered it gives a game challenge instead. Different answers give
# different probabilities, which gives different advice (step 3 wants at least two
# different player situations).

from bayesian import BayesNet
import constants as const
from questionBank import QuestionBank

# ----- game assumptions (we made these numbers up, they are NOT UST data) -----
P_PRACTICED_PRIOR = 0.5           # only matters when we don't know if they practiced
P_MASTERY_IF_PRACTICED = 0.6      # seeing the question in the game makes knowing it a bit more likely
P_MASTERY_IF_NOT_PRACTICED = 0.4
P_SLIP = 0.1                      # someone who knows it can still click the wrong one 10% of the time
P_GUESS = {"tf": 0.5, "mc": 0.25} # chance of guessing right: 1 out of 2 for T/F, 1 out of 4 for MC

MASTERED = 0.8  # if P(Mastery) is at least this we count the topic as mastered


def build_topic_net(records):
    """Makes the Bayes net for one topic using that topic's answers."""
    net = BayesNet()
    net.add("Practiced", [], P_PRACTICED_PRIOR)
    net.add("Mastery", ["Practiced"], {True: P_MASTERY_IF_PRACTICED,
                                       False: P_MASTERY_IF_NOT_PRACTICED})
    for r in records:
        # P(correct | knows it) = 1 - slip, P(correct | doesn't know it) = the guess chance.
        # Since guessing an MC question is harder, getting one right counts for more than a T/F.
        net.add(r["id"], ["Mastery"], {True: 1 - P_SLIP, False: P_GUESS[r["kind"]]})
    return net


def mastery_probability(records, practiced=None):
    """P(Mastery = True | answers for this topic, and practiced if we know it).

    If practiced is None we just leave it out of the evidence and the enumeration
    adds up both cases, instead of us guessing one.
    """
    net = build_topic_net(records)
    evidence = {r["id"]: r["correct"] for r in records}
    if practiced is not None:
        evidence["Practiced"] = practiced
    return net.ask("Mastery", evidence)[True]


def in_game_questions():
    """topic -> list of (position in the game, question) for the game's own questions.

    We read them from a new QuestionBank so it always matches what the game asks.
    The game gives them out in list order, one each round.
    """
    by_topic = {}
    for position, q in enumerate(QuestionBank().questions, start=1):
        by_topic.setdefault(q["topic"], []).append((position, q))
    return by_topic


def practiced_topics(game_summary):
    """Topics whose in-game question the player answered. None if we have no game data."""
    if not game_summary or "ingame_questions_answered" not in game_summary:
        return None
    answered = set(game_summary["ingame_questions_answered"])
    return {q["topic"] for q in QuestionBank().questions if q["id"] in answered}


def estimate_topics(records, game_summary=None):
    """P(Mastery) for every topic in the records, in the same order as the quiz."""
    practiced = practiced_topics(game_summary)
    by_topic = {}
    for r in records:
        by_topic.setdefault(r["topic"], []).append(r)

    estimates = {}
    for topic, topic_records in by_topic.items():
        was_practiced = None if practiced is None else (topic in practiced)
        estimates[topic] = mastery_probability(topic_records, was_practiced)
    return estimates


def recommend(records, game_summary=None):
    """The AI's decision. Returns a dict (it gets saved in the JSON too).

    "review"    -> the weakest topic is under MASTERED, so tell them what to do about it
    "challenge" -> everything is mastered, so we look at how their game went instead
    """
    estimates = estimate_topics(records, game_summary)
    practiced = practiced_topics(game_summary)

    # if two topics tie, min() picks the first one, so the result is always the same
    weakest = min(estimates, key=estimates.get)
    p_weak = estimates[weakest]

    result = {
        "estimates": estimates,
        "weakest_topic": weakest,
        "weakest_probability": p_weak,
    }

    if p_weak >= MASTERED:
        result["decision"] = "challenge"
        result["message"] = _challenge_message(estimates, game_summary)
        return result

    topic_records = [r for r in records if r["topic"] == weakest]
    correct = sum(r["correct"] for r in topic_records)
    missed = [r for r in topic_records if not r["correct"]]

    if missed:
        lines = [f"Focus topic: {weakest} ({correct}/{len(topic_records)} correct, "
                 f"estimated mastery {p_weak:.0%})."]
    else:
        # they didn't miss anything but there isn't enough evidence yet
        # (one T/F answer right could just be a lucky guess)
        lines = [f"Least certain topic: {weakest} ({correct}/{len(topic_records)} correct, but estimated "
                 f"mastery is only {p_weak:.0%} because a few answers could be lucky guesses)."]
    for r in missed:
        lines.append(f"  Review: {r['feedback']}")
    lines.append("  " + _game_action(weakest, practiced))

    result["decision"] = "review"
    result["message"] = "\n".join(lines)
    return result


def _game_action(topic, practiced):
    """Turns the weak topic into something to actually do in our game (uses the question order and rewards)."""
    entries = in_game_questions().get(topic)
    if not entries:
        return "This topic is not in the game's question set; review the feedback above."

    position, question = entries[0]
    resource, amount = question["reward"]
    resource_name = resource.replace("_", " ")

    if practiced is None:
        # before the game (or no game data), so just tell them which question to look for
        return (f"In the game, watch for the {topic} question (sustainability question #{position}); "
                f"answering it correctly earns +{amount} {resource_name}.")
    if topic in practiced:
        # they saw it in the game and still got it wrong on the quizzes, so they should reread it
        return (f"You reached the {topic} question in the game, but the quizzes show it hasn't stuck yet. "
                f"Reread its feedback, then replay and aim to earn the +{amount} {resource_name} reward.")
    # they never got to it (the game gives one question per round, in order)
    return (f"You never reached the {topic} question in the game: it is question #{position}, and the game "
            f"offers one question per round. Next game, use 'Sustainability Question' every round "
            f"to reach it (+{amount} {resource_name}).")


def _challenge_message(estimates, game_summary):
    """Everything is mastered, so the advice is based on how their game went."""
    lowest = min(estimates.values())
    base = f"All topics look mastered (lowest estimate {lowest:.0%})."

    score = (game_summary or {}).get("campus_score")
    if score is None:
        return base + " Next: play the game and apply what you know to keep campus demand covered."
    if score < const.TARGET_SCORE:
        return (base + f" Your campus score was {score:.1f}%, below the {const.TARGET_SCORE}% target: "
                "your knowledge is ahead of your strategy. Next game, upgrade buildings early to lower "
                "high-demand risk and deliver to the neediest buildings first.")
    return (base + f" Your campus score was {score:.1f}% (target {const.TARGET_SCORE}%). "
            "Challenge: replay and beat that score while spending less on the advisor.")
