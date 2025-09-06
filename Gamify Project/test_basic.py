import tester3
import unittest
#from gradescope_utils.autograder_utils.decorators import weight, visibility, number


class TestBasicCases(unittest.TestCase):

    def setUp(self):
        tester3.initialize()
    
    #weight(1)
    #visibility("visible")
    def test_function_names(self):
        tester3.get_cur_hedons()
        tester3.get_cur_health()
        tester3.offer_star("running")
        tester3.perform_activity("running", 10)
        tester3.star_can_be_taken("running")
        tester3.most_fun_activity_minute()
 
	
    
    #weight(1)
    #visibility("visible")    
    def test1(self):
        tester3.perform_activity("running", 30)
        self.assertEqual(tester3.get_cur_health(), 90)
    
    #weight(1)
    #visibility("visible")        
    def test2(self):
        tester3.perform_activity("running", 30)
        self.assertEqual(tester3.get_cur_hedons(), -20)

    #weight(1)
    #visibility("visible")        
    def test3(self):
        tester3.perform_activity("running", 30)
        self.assertEqual(tester3.most_fun_activity_minute(),"resting")

    #weight(1)
    #visibility("after_due_date")                
    def test4(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        self.assertEqual(tester3.most_fun_activity_minute(),"running")
    
    #weight(1)
    #visibility("after_due_date")                
    def test5(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        tester3.perform_activity("textbooks", 30)
        self.assertEqual(tester3.get_cur_health(), 150)

    
    #weight(1)
    #visibility("after_due_date")        
    def test6(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        tester3.perform_activity("textbooks", 30)
        self.assertEqual(tester3.get_cur_hedons(), -80)        
    
    #weight(1)
    #visibility("after_due_date")            
    def test7(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        tester3.perform_activity("textbooks", 30)
        tester3.offer_star("running")
        tester3.perform_activity("running", 20)
        self.assertEqual(tester3.get_cur_health(), 210)

    #weight(1)
    #visibility("after_due_date")        
    def test8(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        tester3.perform_activity("textbooks", 30)
        tester3.offer_star("running")
        tester3.perform_activity("running", 20)
        self.assertEqual(tester3.get_cur_hedons(), -90)

    #weight(1)
    #visibility("after_due_date")        
    def test9(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        tester3.perform_activity("textbooks", 30)
        tester3.offer_star("running")
        tester3.perform_activity("running", 20)
        tester3.perform_activity("running", 170)
        self.assertEqual(tester3.get_cur_health(), 700)

    #weight(1)
    #visibility("after_due_date")        
    def test10(self):
        tester3.perform_activity("running", 30)
        tester3.perform_activity("resting", 30)
        tester3.offer_star("running")
        tester3.perform_activity("textbooks", 30)
        tester3.offer_star("running")
        tester3.perform_activity("running", 20)
        tester3.perform_activity("running", 170)
        self.assertEqual(tester3.get_cur_hedons(), -430)
    
if __name__ == '__main__':
    unittest.main()
