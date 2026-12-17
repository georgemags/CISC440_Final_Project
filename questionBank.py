QUESTIONS = [
    {
        "id": 1, # Question label
        "topic": "Student Sustainability Leadership Program",
        "header": "Which of the following is true about the Student Sustainability Leadership Program (SSLP)?",
        "options": ("A. It is a student employment opportunity designed to prepare the next generation of environmental leaders.\n"
                    "B. It provides hands-on experience with sustainability on campus.\n"
                    "C. It increases student sustainability knowledge and action through peer-education.\n"
                    "D. All of the above."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3, # The index of the correct answer choice.
        "feedback": "All of the above: SSLP is a student job, gives hands-on campus sustainability experience, and teaches through peer-education.",
        "reward": ("school_supplies", 5) # You only get this if you get the question right.
    },
    {
        "id": 2,
        "topic": "Energy",
        "header": "Statement: Keeping blinds closed during the hottest parts of the day to limit excess heat in the summer is a way to conserve energy.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "True: closed blinds keep the sun's heat out, so cooling uses less energy.",
        "reward": ("lightbulbs", 5)
    },
    {
        "id": 3,
        "topic": "Energy",
        "header": "Which of the following is NOT a way to conserve energy?",
        "options": ("A. Unplugging any devices when not in use.\n"
                    "B. Turning off lights when leaving the room.\n"
                    "C. Keeping windows closed to retain heat indoors in the winter.\n"
                    "D. Washing laundry in small loads instead of full loads."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "Washing full loads of laundry saves energy, since each load of laundry takes energy to wash.",
        "reward": ("lightbulbs", 5)
    },
    {
        "id": 4,
        "topic": "Food",
        "header": "Which of the following is NOT a helpful tip for reducing food waste?",
        "options": ("A. Storing produce properly.\n"
                    "B. Planning meals at the beginning of the week.\n"
                    "C. Only purchasing what you need.\n"
                    "D. Storing all items from the store in the refrigerator."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "A-C are all proper tips; D is not a great way to store food.",
        "reward": ("trash_bags", 5)
    },
    {
        "id": 5,
        "topic": "Food",
        "header": "Statement: You get 25 cents off for bringing a reusable cup at campus coffee shops.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "True: bringing a reusable cup gets you 25 cents off at campus coffee shops.",
        "reward": ("trash_bags", 5)
    },
    {
        "id": 6,
        "topic": "Water",
        "header": "Which of the following is NOT a way to conserve water?",
        "options": ("A. Eating more plant-based meals.\n"
                    "B. Taking shorter showers.\n"
                    "C. Leaving the sink on while brushing your teeth.\n"
                    "D. Only washing full loads of laundry."),
        "choices": ["A", "B", "C", "D"],
        "answer": 2,
        "feedback": "Leaving the sink on while brushing your teeth wastes water. Please don't do that.",
        "reward": ("cleaning_supplies", 5)
    },
    {
        "id": 7,
        "topic": "Academics/Research",
        "header": ("The Sustainable Communities Partnership (SCP) collaborates with local and regional government, "
                   "non-profit, and campus partners to integrate sustainability projects important to communities "
                   "into St. Thomas courses. Which of the following disciplines have courses that have included an SCP project?"),
        "options": ("A. Marketing\n"
                    "B. Engineering\n"
                    "C. Theology\n"
                    "D. All of the above and more!"),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "All of the above and more: SCP projects have been part of marketing, engineering, theology and other courses.",
        "reward": ("school_supplies", 5)
    },
    {
        "id": 8,
        "topic": "Reuse",
        "header": "Dining Services reduces waste by:",
        "options": ("A. Safely recovering leftover food to be donated.\n"
                    "B. Offering reusable to-go containers in T's.\n"
                    "C. Offering a discount for bringing your own reusable cup to campus coffee shops.\n"
                    "D. All of the above."),
        "choices": ["A", "B", "C", "D"],
        "answer": 3,
        "feedback": "All of the above: Dining Services recovers leftover food, offers reusable to-go containers, and discounts reusable cups.",
        "reward": ("cleaning_supplies", 5)
    },
    {
        "id": 9,
        "topic": "Recycling",
        "header": "At St. Thomas, plastics with a number _ in the recycling triangle are NOT accepted for recycling",
        "options": ("A. 1\n"
                    "B. 2\n"
                    "C. 4\n"
                    "D. 5"),
        "choices": ["A", "B", "C", "D"],
        "answer": 2,
        "feedback": "Only plastics #1, #2, #5 in the recycling triangle can be recycled on campus.",
        "reward": ("trash_bags", 5)
    },
    {
        "id": 10,
        "topic": "Organics Recycling",
        "header": "Statement: At St. Thomas, items that are placed in the green organics recycling bins are turned into compost that can be used in gardens and lawns.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "True: items in the green organics bins are turned into compost for gardens and lawns.",
        "reward": ("trash_bags", 5)
    },
    {
        "id": 11,
        "topic": "Water",
        "header": "Statement: The water that collects in the storm drains located on campus and the surrounding streets ends up in the Mississippi River.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "True: storm drains on and around campus lead to the Mississippi River.",
        "reward": ("cleaning_supplies", 5)
    },
    {
        "id": 12,
        "topic": "Specialized Recycling",
        "header": "Statement: Plastic bags are accepted for recycling at the specialized recycling stations on campus.",
        "options": "True or False?",
        "choices": ["true", "false"],
        "answer": 0,
        "feedback": "True: plastic bags don't belong in the blue bins; reuse them or bring them to the specialized recycling stations.",
        "reward": ("trash_bags", 5)
    },
]


class QuestionBank:
    def __init__(self):
        self.questions = QUESTIONS[:10]
        self.answered = set() # IDs of questions already answered.
        self.topics = []
        for q in self.questions:
            if q["topic"] not in self.topics:
                self.topics.append(q["topic"])
        
    # Needs implementation. The user should be able to answer ONE question per round before they proceed to the next round.
    # If they get the question right, they get a small reward. If they get it wrong, they get nothing.
    # Do not tie this to the random "bad luck" events that the player will have to deal with since with some runs the player
    # might never otherwise encounter the questions at all depending on the seed; give the chance to answer one question per
    # round until they run out of questions.    
    def next_question(self):
        for question in self.questions:

            if question["id"] not in self.answered:

                return question
        
        return None
    
    # Is what the user typed in to answer the question correct? Did they even type IN an answer at all? Reward them only if they answered correctly.
    def check(self, question_id, choice):
        question = None
        for q in self.questions: # Find the question.
            if (q["id"] == question_id):
                question = q
                break
        if (question is None or question_id in self.answered):
            return (False, None) # Unknown or an already answered question.
        
        self.answered.add(question_id)
        
        pickedAnswer = None # What the user types in.
        for i in range(len(question["choices"])):
            if (question["choices"][i].lower() == choice.strip().lower()):
                pickedAnswer = i
        
        if (pickedAnswer == question["answer"]):
            return (True, question["reward"])
        return (False, None)
    