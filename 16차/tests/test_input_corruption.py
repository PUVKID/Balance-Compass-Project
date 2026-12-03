import unittest
from bandlab.inputs import parse_extension

class DailyBlockCorruption(unittest.TestCase):
    def test_invalid_date_inside_data_is_not_silent_end_of_block(self):
        text='Average Value Weighted Returns -- Daily\n,A,B\n20260102,1,2\n2026010X,3,4\n20260106,5,6\n'
        with self.assertRaises(ValueError):parse_extension(text,'Average Value Weighted Returns -- Daily',2)

if __name__=='__main__':unittest.main()
