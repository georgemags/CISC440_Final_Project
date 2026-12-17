# Learning Mode (Part 3) - the pre-quiz and post-quiz questions
#
# Where they came from: the "Eco Facts | UST Pre-Test and Post-Test" files on Canvas
# (CISC440_Sustainability_MCQ.html and CISC440_Sustainability_TrueFalse.html).
#   PRE_QUIZ  = the True/False questions
#   POST_QUIZ = the Multiple Choice questions
#
# We didn't use questionBank.py for the quizzes because QuestionBank.check() marks a
# question as answered for good. If the quiz used it, the in-game questions would
# already be used up before the game even started.
#
# Why these 8 topics: they're the same topics as the game's 10 in-game questions
# (QuestionBank uses QUESTIONS[:10]). The source file also has Pollinator Path, Bike
# and Specialized Recycling, but those never come up in the game so the game can't
# help with them. We spelled the topics exactly like questionBank.py so we can match
# quiz results to the in-game questions.
#
# Both quizzes have the same 8 topics in the same order but different questions,
# so they're comparable.
# Heads up for the report: a lot of the post-quiz MC questions are almost the same as
# the in-game ones. That's on purpose since the game is supposed to teach them, but
# it's another reason a better post score doesn't prove the game caused learning.
#
# "kind" is "tf" or "mc". The Bayes part uses this because guessing a T/F right is
# easier (50%) than guessing a 4 option MC (25%), so getting an MC right says more.

PRE_QUIZ = [
    {
        "id": "pre1",
        "kind": "tf",
        "topic": "Student Sustainability Leadership Program",
        "header": "Statement: The Student Sustainability Leadership Program (SSLP) is only for students with environmental majors.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 1,
        "feedback": "SSLP is open to students from any major.",
    },
    {
        "id": "pre2",
        "kind": "tf",
        "topic": "Energy",
        "header": "Statement: Keeping blinds closed during the hottest parts of a summer day to limit excess heat is a way to conserve energy.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "Closing blinds can reduce excess indoor heat, so cooling uses less energy.",
    },
    {
        "id": "pre3",
        "kind": "tf",
        "topic": "Food",
        "header": "Statement: You get 25 cents off for bringing a reusable cup at campus coffee shops.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "Campus coffee shops give a 25-cent discount for a reusable cup.",
    },
    {
        "id": "pre4",
        "kind": "tf",
        "topic": "Water",
        "header": "Statement: Water collected in storm drains on campus and surrounding streets ends up in the Mississippi River.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "Stormwater from the area flows toward the Mississippi River.",
    },
    {
        "id": "pre5",
        "kind": "tf",
        "topic": "Academics/Research",
        "header": "Statement: St. Thomas does not offer a sustainability minor.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 1,
        "feedback": "The Department of Earth, Environment, and Society offers a sustainability minor open to all majors.",
    },
    {
        "id": "pre6",
        "kind": "tf",
        "topic": "Reuse",
        "header": "Statement: Tommies Closet is a monthly pop-up where students can shop for secondhand clothes donated by fellow Tommies.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "Tommies Closet encourages reuse of donated clothing.",
    },
    {
        "id": "pre7",
        "kind": "tf",
        "topic": "Recycling",
        "header": "Statement: Plastic bags can be recycled in the blue recycling bins around campus.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 1,
        "feedback": "Plastic bags do not go in the blue bins; reuse them or take them to specialized recycling.",
    },
    {
        "id": "pre8",
        "kind": "tf",
        "topic": "Organics Recycling",
        "header": "Statement: Items placed in the green organics recycling bins at St. Thomas are turned into compost for gardens and lawns.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "Organics recycling creates compost.",
    },
]

POST_QUIZ = [
    {
        "id": "post1",
        "kind": "mc",
        "topic": "Student Sustainability Leadership Program",
        "header": "Which of the following is true about the Student Sustainability Leadership Program (SSLP)?",
        "options": ("A. It is a student employment opportunity designed to prepare the next generation of environmental leaders.\n"
                    "B. It provides hands-on experience with sustainability on campus.\n"
                    "C. It increases student sustainability knowledge and action through peer-education.\n"
                    "D. All of the above."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "SSLP combines student employment, hands-on sustainability experience, and peer education.",
    },
    {
        "id": "post2",
        "kind": "mc",
        "topic": "Energy",
        "header": "Which of the following is NOT a way to conserve energy?",
        "options": ("A. Unplugging devices when not in use.\n"
                    "B. Turning off lights when leaving the room.\n"
                    "C. Keeping windows closed to retain heat indoors in winter.\n"
                    "D. Washing laundry in small loads instead of full loads."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "Washing full loads saves energy because each laundry cycle uses energy.",
    },
    {
        "id": "post3",
        "kind": "mc",
        "topic": "Food",
        "header": "Which of the following is NOT a helpful tip for reducing food waste?",
        "options": ("A. Storing produce properly.\n"
                    "B. Planning meals at the beginning of the week.\n"
                    "C. Only purchasing what you need.\n"
                    "D. Storing all items from the store in the refrigerator."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "Not every food item belongs in the refrigerator.",
    },
    {
        "id": "post4",
        "kind": "mc",
        "topic": "Water",
        "header": "Which of the following is NOT a way to conserve water?",
        "options": ("A. Eating more plant-based meals.\n"
                    "B. Taking shorter showers.\n"
                    "C. Leaving the sink on while brushing your teeth.\n"
                    "D. Only washing full loads of laundry."),
        "choices": ["A", "B", "C", "D"],
        "answer": 2,
        "feedback": "Turning off the sink while brushing helps conserve water.",
    },
    {
        "id": "post5",
        "kind": "mc",
        "topic": "Academics/Research",
        "header": "Which disciplines have included Sustainable Communities Partnership (SCP) projects in St. Thomas courses?",
        "options": ("A. Marketing\n"
                    "B. Engineering\n"
                    "C. Theology\n"
                    "D. All of the above and more!"),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "SCP projects have involved marketing, engineering, theology, and additional disciplines.",
    },
    {
        "id": "post6",
        "kind": "mc",
        "topic": "Reuse",
        "header": "Dining Services reduces waste by...",
        "options": ("A. Safely recovering leftover food for donation.\n"
                    "B. Offering reusable to-go containers in T's.\n"
                    "C. Offering discounts for reusable cups at campus coffee shops.\n"
                    "D. All of the above."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "All three initiatives reduce waste.",
    },
    {
        "id": "post7",
        "kind": "mc",
        "topic": "Recycling",
        "header": "At St. Thomas, plastics with which number in the recycling triangle are NOT accepted in campus recycling?",
        "options": ("A. 1\n"
                    "B. 2\n"
                    "C. 4\n"
                    "D. 5"),
        "choices": ["A", "B", "C", "D"],
        "answer": 2,
        "feedback": "Campus recycling accepts plastics #1, #2, and #5, but not #4.",
    },
    {
        "id": "post8",
        "kind": "mc",
        "topic": "Organics Recycling",
        "header": "All of the following are accepted for organics recycling (compost), EXCEPT:",
        "options": ("A. All food scraps\n"
                    "B. Napkins\n"
                    "C. All paper cups\n"
                    "D. Flower trimmings"),
        "choices": ["A", "B", "C", "D"],
        "answer": 2,
        "feedback": "Paper cups need a BPI logo to be accepted for organics recycling.",
    },
]
