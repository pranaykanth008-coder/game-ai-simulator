import random
import uuid


class QuestionGenerator:
    def __init__(self):
        # simple question banks with keywords for evaluation
        self.banks = {
            'hr': [
                {'text': 'Tell me about yourself.', 'keywords': ['team', 'experience', 'skills'], 'time': 60, 'difficulty': 1},
                {'text': 'Describe a conflict you resolved at work.', 'keywords': ['conflict', 'approach', 'result'], 'time': 75, 'difficulty': 2},
                {'text': 'Why do you want to work here?', 'keywords': ['company', 'culture', 'mission'], 'time': 60, 'difficulty': 1},
                {'text': 'What are your strengths and weaknesses?', 'keywords': ['strengths', 'weaknesses', 'improvement'], 'time': 80, 'difficulty': 2},
                {'text': 'How do you handle stress and pressure?', 'keywords': ['stress', 'pressure', 'balance'], 'time': 75, 'difficulty': 1},
                {'text': 'Describe a successful team project.', 'keywords': ['collaboration', 'teamwork', 'impact'], 'time': 80, 'difficulty': 2},
                {'text': 'Where do you see yourself in five years?', 'keywords': ['growth', 'future', 'career'], 'time': 70, 'difficulty': 1},
                {'text': 'How do you stay motivated during difficult tasks?', 'keywords': ['motivation', 'goals', 'routine'], 'time': 70, 'difficulty': 2},
                {'text': 'Tell me about a time you learned something new quickly.', 'keywords': ['learning', 'adapt', 'skill'], 'time': 75, 'difficulty': 2},
                {'text': 'Why are you leaving your current role?', 'keywords': ['change', 'challenge', 'growth'], 'time': 75, 'difficulty': 2},
            ],
            'technical': [
                {'text': 'Explain the difference between TCP and UDP.', 'keywords': ['connection', 'reliable', 'latency', 'packets'], 'time': 90, 'difficulty': 1},
                {'text': 'What is a RESTful API? Describe its principles.', 'keywords': ['stateless', 'resources', 'http', 'verbs'], 'time': 90, 'difficulty': 1},
                {'text': 'Explain how a hashmap works and handle collisions.', 'keywords': ['hash', 'buckets', 'collision', 'chaining', 'probing'], 'time': 120, 'difficulty': 2},
                {'text': 'What is object-oriented programming and its main pillars?', 'keywords': ['classes', 'inheritance', 'encapsulation', 'polymorphism'], 'time': 90, 'difficulty': 2},
                {'text': 'Compare a stack and a queue.', 'keywords': ['stack', 'queue', 'fifo', 'lifo'], 'time': 80, 'difficulty': 1},
                {'text': 'Describe the different types of SQL JOINs.', 'keywords': ['inner', 'outer', 'left', 'right', 'join'], 'time': 100, 'difficulty': 2},
                {'text': 'How does HTTP caching work?', 'keywords': ['cache', 'headers', 'expires', 'etag'], 'time': 100, 'difficulty': 3},
                {'text': 'What is a database index and why is it useful?', 'keywords': ['index', 'performance', 'query', 'lookup'], 'time': 90, 'difficulty': 2},
                {'text': 'Explain recursion and the base case.', 'keywords': ['recursion', 'base', 'stack', 'function'], 'time': 90, 'difficulty': 2},
                {'text': 'What are microservices and how are they different from monoliths?', 'keywords': ['microservices', 'monolith', 'services', 'scalable'], 'time': 110, 'difficulty': 3},
            ],
            'aptitude': [
                {'text': 'If a train travels 60 miles in 1.5 hours, what is its average speed?', 'keywords': ['distance', 'time', 'speed'], 'time': 40, 'difficulty': 1},
                {'text': 'Explain how to compute the LCM of two numbers.', 'keywords': ['prime', 'factors', 'gcd', 'lcm'], 'time': 60, 'difficulty': 1},
                {'text': 'If probability of rain is 0.2, what is the chance it does not rain?', 'keywords': ['probability', 'chance', 'complement'], 'time': 50, 'difficulty': 1},
                {'text': 'A recipe calls for 3 cups of flour for 5 servings. How much for 8 servings?', 'keywords': ['ratio', 'proportion', 'scaling'], 'time': 60, 'difficulty': 1},
                {'text': 'How do you compute mean and median for a set of numbers?', 'keywords': ['mean', 'median', 'average'], 'time': 60, 'difficulty': 1},
                {'text': 'Explain how compound interest works.', 'keywords': ['compound', 'interest', 'rate', 'period'], 'time': 70, 'difficulty': 2},
                {'text': 'What is 25% of 240?', 'keywords': ['percent', 'fraction', 'calculate'], 'time': 50, 'difficulty': 1},
                {'text': 'If one worker takes 6 hours and another takes 4 hours, how long working together?', 'keywords': ['work', 'rate', 'together'], 'time': 70, 'difficulty': 2},
                {'text': 'Find the missing number in the sequence 2, 6, 18, 54, ...', 'keywords': ['sequence', 'pattern', 'multiply'], 'time': 50, 'difficulty': 1},
                {'text': 'How many different ways can you arrange the letters in the word HELLO?', 'keywords': ['permutation', 'arrange', 'repeat'], 'time': 70, 'difficulty': 2},
            ],
            'coding': [
                {'text': 'What is the output of this Python code?', 'code': 'nums = [1, 2, 3]\nprint(nums[::-1])', 'keywords': ['[3, 2, 1]', 'reverse', 'slicing'], 'time': 90, 'difficulty': 1, 'type': 'code'},
                {'text': 'What does this JavaScript code print?', 'code': 'function double(x) {\n  return x * 2;\n}\nconsole.log(double(4));', 'keywords': ['8', 'double', 'console.log'], 'time': 90, 'difficulty': 1, 'type': 'code'},
                {'text': 'What will the value of count be after running this code?', 'code': 'count = 0\nfor i in range(3):\n    count += i\nprint(count)', 'keywords': ['3', 'sum', 'range(3)', '0+1+2'], 'time': 100, 'difficulty': 2, 'type': 'code'},
                {'text': 'Does this code have a bug? If yes, explain and fix it.', 'code': 'def add_items(lst, item=[]):\n    item.append(lst)\n    return item', 'keywords': ['mutable default', 'list', 'append', 'bug', 'shared state'], 'time': 140, 'difficulty': 3, 'type': 'code'},
                {'text': 'What is the output of this Python list comprehension?', 'code': 'result = [x*x for x in range(5) if x % 2 == 0]\nprint(result)', 'keywords': ['[0, 4, 16]', 'list comprehension', 'range(5)', 'even'], 'time': 100, 'difficulty': 2, 'type': 'code'},
                {'text': 'How many times will "hi" be printed by this JavaScript loop?', 'code': 'for (let i = 0; i < 3; i++) {\n  console.log("hi");\n}', 'keywords': ['3', 'three', 'i < 3', 'loop'], 'time': 90, 'difficulty': 1, 'type': 'code'},
                {'text': 'What does this dictionary/object contain after execution?', 'code': 'a = { "x": 1 }\na["y"] = 2\nprint(a)', 'keywords': ['{"x": 1, "y": 2}', 'dictionary', 'object', 'key', 'value'], 'time': 100, 'difficulty': 2, 'type': 'code'},
                {'text': 'What is the time complexity of iterating over this list?', 'code': 'items = [1, 2, 3, 4]\nfor item in items:\n    print(item)', 'keywords': ['O(n)', 'linear', 'iterate', 'list'], 'time': 90, 'difficulty': 1, 'type': 'code'},
                {'text': 'What is the result of this Python conditional?', 'code': 'x = 10\nif x > 5:\n    print("big")\nelse:\n    print("small")', 'keywords': ['big', 'x > 5', 'conditional'], 'time': 90, 'difficulty': 1, 'type': 'code'},
                {'text': 'Explain the output of this Python snippet.', 'code': 'a = [1, 2]\nb = a\nb.append(3)\nprint(a)', 'keywords': ['[1, 2, 3]', 'alias', 'reference', 'list'], 'time': 110, 'difficulty': 2, 'type': 'code'},
            ]
        }

        # flatten with ids
        self._index = {}
        for cat, items in self.banks.items():
            for item in items:
                q = item.copy()
                q['id'] = str(uuid.uuid4())
                q['category'] = cat
                self._index[q['id']] = q

    def next_question(self, category='technical', difficulty=1, exclude_ids=None):
        """Return a question avoiding IDs in `exclude_ids` when possible."""
        exclude_ids = set(exclude_ids or [])
        pool = [q for q in self._index.values() if q['category'] == category and q['id'] not in exclude_ids]
        if pool:
            # Prefer questions at or below the requested difficulty when available.
            easy_pool = [q for q in pool if q.get('difficulty', 1) <= difficulty]
            if easy_pool:
                q = random.choice(easy_pool)
            else:
                q = random.choice(pool)
        else:
            # If all available questions have been asked, allow repeats.
            fallback = [q for q in self._index.values() if q['category'] == category]
            q = random.choice(fallback)
        return {
            'id': q['id'],
            'text': q['text'],
            'code': q.get('code'),
            'type': q.get('type'),
            'time': q.get('time', 60),
            'category': q['category'],
            'difficulty': q.get('difficulty', 1)
        }

    def get_question_by_id(self, qid):
        return self._index.get(qid, None)
