import unittest

from app.interview.interview_config import InterviewConfig
from app.interview.question_bank import InterviewQuestion
from app.interview.question_selector import QuestionSelector

class TestQuestionSelector(unittest.TestCase):
    def setUp(self):
       self.questions = [
           InterviewQuestion(
               text="Question A",
               category="technical",
               difficulty="senior"
           ),
           InterviewQuestion(
               text="Question B",
               category="technical",
               difficulty="senior"
           ),
           InterviewQuestion(
               text="Question C",
               category="technical",
               difficulty="junior"
           ),
           InterviewQuestion(
                text="Question D",
                category="behavioral",
                difficulty="senior",
            ),
       ]
       
       self.selector = QuestionSelector(self.questions)
       
    def test_selects_matching_questions(self):
        config = InterviewConfig(
            category="technical",
            difficulty="senior",
            question_count=2,
        )
        
        selected = self.selector.select(config)
        
        self.assertEqual(len(selected), 2)
        self.assertTrue(
            all(
                question.category == "technical"
                and question.difficulty == "senior"
                for question in selected
            )
        )
    
    def test_does_not_select_duplicate_question(self):
        config = InterviewConfig(
            category="technical",
            difficulty="senior",
            question_count=2,
        )
        
        selected = self.selector.select(config)
        
        self.assertEqual(
            len({question.text for question in selected}),
            2
        )
    
    def test_raises_when_not_enough_question_exists(self):
        config = InterviewConfig(
            category="technical",
            difficulty="senior",
            question_count=3,
        )
        
        with self.assertRaisesRegex(
            ValueError,
            "only 2 are available",
        ):
            self.selector.select(config)

if __name__ == "__main__":
    unittest.main()