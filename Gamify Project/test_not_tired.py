import tester3
import unittest
# from gradescope_utils.autograder_utils.decorators import weight, number, visibility


class TestNotTiredBasic(unittest.TestCase):

    def __init__(self, *args, **kwargs):
        super(TestNotTiredBasic, self).__init__(*args, **kwargs)
        self.start_health = 0
        self.start_hedons = 0
    
    def prepare(self):
        tester3.initialize()

    def setUp(self):
        self.prepare()

    #weight(1)
    #visibility("after_due_date") 
    def test_health_points_when_running_1min(self):
        tester3.perform_activity("running",1)
        self.assertEqual(tester3.get_cur_health(), self.start_health + 3)

    #weight(1)
    #visibility("after_due_date")         
    def test_health_points_when_carrying_1min(self):
        tester3.perform_activity("textbooks",1)
        self.assertEqual(tester3.get_cur_health(), self.start_health + 2)

    #weight(1)
    #visibility("after_due_date")         
    def test_hedon_points_when_running_1min(self):
        tester3.perform_activity('running',1)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons+2)
    #weight(1)
    #visibility("after_due_date")         
    def test_hedon_points_when_carrying_1min(self):
        tester3.perform_activity('textbooks',1)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons+1)
    #weight(1)
    #visibility("after_due_date")         
    def test_most_fun_act(self):
        self.assertEqual(tester3.most_fun_activity_minute(), 'running')

    #weight(1)
    #visibility("after_due_date")     
    def test_hedons_10min_run(self):
        tester3.perform_activity("running",10)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons+20)    

    #weight(1)
    #visibility("after_due_date") 
    def test_hedons_20min_carry(self):
        tester3.perform_activity("textbooks",20)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons+20)

    #weight(1)
    #visibility("after_due_date") 
    def test_hedons_11min_run(self):
        tester3.perform_activity("running",11)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons+18)

    #weight(1)
    #visibility("after_due_date") 
    def test_hedons_21min_carry(self):
        tester3.perform_activity("textbooks",21)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons+19)
        
    #weight(1)
    #visibility("after_due_date") 
    def test_health_long_run1(self):
        tester3.perform_activity("running",180)
        self.assertEqual(tester3.get_cur_health(), self.start_health + 3*180)
        
    #weight(1)
    #visibility("after_due_date") 
    def test_health_long_run2(self):
        tester3.perform_activity("running",190)
        self.assertEqual(tester3.get_cur_health(), self.start_health + 3*180+10)

    #weight(1)
    #visibility("after_due_date") 
    def test_hedon_long_run1(self):
        tester3.perform_activity("running",180)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons + 20-2*170)
        
    #weight(1)
    #visibility("after_due_date") 
    def test_hedon_long_run2(self):
        tester3.perform_activity("running",190)
        self.assertEqual(tester3.get_cur_hedons(), self.start_hedons + 20-2*180)


class TestNotTiredAfterRest1(TestNotTiredBasic):    
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.perform_activity("resting",240)
        self.start_health = 3
        self.start_hedons = 2

class TestNotTiredAfterRest2(TestNotTiredBasic):    
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.perform_activity("resting",100)
        tester3.perform_activity("resting",140)
        self.start_health = 3
        self.start_hedons = 2
    
class TestNotTiredAfterRest2(TestNotTiredBasic):    
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.perform_activity("resting",100)
        tester3.perform_activity("resting",140)
        self.start_health = 3
        self.start_hedons = 2

class TestTiredRunningStarRest1(TestNotTiredBasic):    
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.offer_star("running")
        tester3.perform_activity("running",1)
        tester3.perform_activity("resting",240)
        self.start_health = 6
        self.start_hedons = 2 + 1

class TestTiredRunningStarRest2(TestNotTiredBasic):    
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.offer_star("running")
        tester3.perform_activity("resting",240)
        self.start_health = 3
        self.start_hedons = 2

class TestTiredCarryingStarRest1(TestNotTiredBasic):    
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.offer_star("textbooks")
        tester3.perform_activity("textbooks",1)
        tester3.perform_activity("resting",240)
        self.start_health = 3+2
        self.start_hedons = 2 + (3-2)

class TestTiredCarryingStarRest2(TestNotTiredBasic):  
    def prepare(self):
        tester3.initialize()
        tester3.perform_activity("running",1)
        tester3.offer_star("textbooks")
        tester3.perform_activity("resting",240)
        self.start_health = 3
        self.start_hedons = 2

if __name__ == '__main__':
    unittest.main()
