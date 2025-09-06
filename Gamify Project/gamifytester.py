def initialize():
    '''Initializes the global variables needed for the simulation.
    Note: this function is incomplete, and you may want to modify it'''

    global cur_hedons, cur_health

    global cur_time
    global last_activity, last_activity_duration

    global last_finished
    global bored_with_stars
    global cur_star

    cur_hedons = 0
    cur_health = 0

    cur_star = None
    cur_star_activity = None
    bored_with_stars = False

    last_activity = None
    last_activity_duration = 0

    cur_time = 0

    last_finished = -1000



def star_can_be_taken(activity): #CHECK THIS CODE

    global cur_star, cur_star_activity

    if cur_star == None:
        return False
    elif cur_star_activity == activity:
        return True
    elif cur_star_activity != activity:
        return False

def offer_star(activity):
    global cur_star
    global cur_star_activity

    if activity == "running":
        cur_star = 1
        cur_star_activity = "running"

    elif activity == "textbooks":
        cur_star = 1
        cur_star_activity = "textbooks"

    elif activity == "resting":
        cur_star = 1
        cur_star_activity = "resting"

    else:
        cur_star == 0

def perform_activity(activity, duration):
    global cur_hedons, cur_health

    global cur_time
    global last_activity, last_activity_duration

    global last_finished
    global bored_with_stars
    global cur_star

#THIS ENTIRE BLOCK OF CODE ASSUMES THE USER IS NOT TIRED AND IS NOT USING A STAR
    if star_can_be_taken(activity) == False and last_activity != "running" and last_activity != "textbooks":

        if activity == "running":
            estimate_hedons_delta(activity, duration)
            estimate_health_delta(activity, duration)
            last_activity_duration += duration
            last_activity = "running" #sets last activity to running

        elif activity == "textbooks":
            estimate_hedons_delta(activity, duration)
            estimate_health_delta(activity, duration)
            last_activity_duration += duration
            last_activity = "textbooks" #sets last activity to textbooks

        elif activity == "resting":
            estimate_hedons_delta(activity, duration)
            estimate_health_delta(activity, duration)
            last_activity_duration = 0
            last_activity = "resting" #sets last activity to resting


#THIS ENTIRE BLOCK OF CODE ASSUMES THE USER IS TIRED AND IS NOT USING A STAR

    elif star_can_be_taken(activity) == False:
        if last_activity == "running" or last_activity == "textbooks":
            if activity == "running":
                cur_hedons -= 2 * duration
            elif activity == "textbooks":
                cur_hedons -= 2 * duration
            elif activity == "resting":
                    last_activity = "resting"
        elif last_activity == "resting":
            last_activity = "resting"


#THIS ENTIRE BLOCK OF CODE ASSUMES THE USER IS NOT TIRED AND IS USING A STAR

    elif star_can_be_taken(activity) == True and last_activity != "running" or last_activity != "textbooks":

        if activity == "running" and duration <= 10 or activity == "textbooks" and duration <= 10:
            cur_hedons += 5 * duration
            cur_health += 3 * duration
            cur_star = None

        elif activity == "running" or "textbooks" and duration > 10:
            cur_hedons += 50
            cur_hedons -= 2 * (duration - 10)
            cur_health += 3 * duration
            cur_star = None

#THIS ENTIRE BLOCK OF CODE ASSUMES THE USER IS TIRED AND IS USING A STAR

    #elif star_can_be_taken(activity) == True:
        #if last_activity == "running" or last_activity == "textbooks":



def get_cur_hedons():
    return cur_hedons

def get_cur_health():
    return cur_health


def most_fun_activity_minute():
    global cur_hedons, cur_health

    global cur_time
    global last_activity, last_activity_duration

    global last_finished
    global bored_with_stars

################################################################################
#These functions are not required, but we recommend that you use them anyway
#as helper functions

def get_effective_minutes_left_hedons(activity):
    '''Return the number of minutes during which the user will get the full
    amount of hedons for activity activity'''
    pass

def get_effective_minutes_left_health(activity):
    pass

def estimate_hedons_delta(activity, duration):
    '''Return the amount of hedons the user would get for performing activity
    activity for duration minutes'''

    global cur_hedons, cur_health, cur_star

#not tired and no star

    if cur_star == None:

        if activity == "running" and last_activity != "running":
            if duration <= 10:
                cur_hedons += 2 * duration
            elif duration > 10:
                cur_hedons += 20
                cur_hedons -= 2 * (duration - 10)

        elif activity == "textbooks" and last_activity != "textbooks":
            if duration <= 20:
                cur_hedons += duration
            elif duration > 20:
                cur_hedons += 20
                cur_hedons -= duration - 20

#tired and no star

    elif cur_star == None:

        if activity == "running" and last_activity == "running":
            cur_hedons -= 2 * duration

        elif activity == "running" and last_activity == "textbooks":
            cur_hedons -= 2 * duration

        elif activity == "textbooks" and last_activity == "textbooks":
            cur_hedons -= 2 * duration

        elif activity == "textbooks" and last_activity == "running":
            cur_hedons -= 2 * duration

#has a star
    elif cur_star == 1:
        if activity == "running" and cur_star_activity == "running":
            if duration <= 10:
                cur_hedons += 3 * duration
            elif duration > 10:
                cur_hedons += 30
        elif activity == "textbook" and cur_star_activity == "textbooks":
            if duration <= 10:
                cur_hedons += 3 * duration
            elif duration > 10:
                cur_hedons += 30
        else:
            cur_hedons += 0
            cur_star = None

def estimate_health_delta(activity, duration):

    global cur_hedons, cur_health

    if activity == "running":
        if duration <= 180:
            cur_health += 3 * duration
        elif duration > 180:
            cur_health += 540
            cur_health += (duration -180)

    elif activity == "textbooks":
        cur_health += 2 * duration

    elif activity == "resting":
        cur_health += 0

################################################################################

if __name__ == '__main__':
    initialize()
    perform_activity("running", 30)
    print(get_cur_hedons())            # -20 = 10 * 2 + 20 * (-2)             # Test 1
    print(get_cur_health())            # 90 = 30 * 3                          # Test 2
    #print(most_fun_activity_minute())  # resting                              # Test 3
    perform_activity("resting", 30)
    offer_star("running")
    #print(most_fun_activity_minute())  # running                              # Test 4
    perform_activity("textbooks", 30)
    print(get_cur_health())            # 150 = 90 + 30*2                      # Test 5
    print(get_cur_hedons())            # -80 = -20 + 30 * (-2)                # Test 6
    offer_star("running")
    perform_activity("running", 20)
    print(get_cur_health())            # 210 = 150 + 20 * 3                   # Test 7
    print(get_cur_hedons())            # -90 = -80 + 10 * (3-2) + 10 * (-2)   # Test 8
    perform_activity("running", 170)
    print(get_cur_health())            # 700 = 210 + 160 * 3 + 10 * 1         # Test 9
    print(get_cur_hedons())            # -430 = -90 + 170 * (-2)              # Test 10

























