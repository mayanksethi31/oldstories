import unittest
from oldstories.memory import Memory, retrieve

class MemoryTests(unittest.TestCase):
    def test_matching_story(self):
        memories = [Memory("a", "Grandpa grew roses"), Memory("b", "Mom baked bread")]
        self.assertEqual(retrieve("roses", memories), [memories[0]])

    def test_no_match(self):
        self.assertEqual(retrieve("spaceship", [Memory("a", "Garden roses")]), [])

    def test_empty_query(self):
        self.assertEqual(retrieve("", [Memory("a", "Garden roses")]), [])

if __name__ == "__main__":
    unittest.main()
