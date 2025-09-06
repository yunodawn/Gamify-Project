def initialize():

    global cur_hedons, cur_health

    global cur_time
    global last_activity, last_activity_duration

    global last_finished
    global bored_with_stars
    global cur_star, cur_star_activity
    global estimated_hedons_delta
    global star_history, star_start

    cur_hedons = 0
    cur_health = 0

    cur_star = 0
    cur_star_activity = None

    bored_with_stars = False
    star_history = 0

    last_activity = None
    last_activity_duration = 0

    cur_time = 0

    last_finished = 0
    star_start = 0

def get_cur_hedons():
    return cur_hedons

def get_cur_health():
    return cur_health

def offer_star(activity):
    global cur_star
    global cur_star_activity
    global star_history
    global bored_with_stars

    if bored_with_stars == True:
        cur_star == 0
    elif activity == "running":
        cur_star = 1
        star_history += 1
        cur_star_activity = "running"

    elif activity == "textbooks":
        cur_star = 1
        star_history += 1
        cur_star_activity = "textbooks"


    else:
        cur_star == 0

def perform_activity(activity, duration):
    global cur_health, cur_hedons
    global last_activity, last_activity_duration
    global cur_star, cur_time, cur_star_activity
    global last_finished
    global bored_with_stars, star_history, star_start

    if activity == "running" or activity == "textbooks" or activity == "resting":
        if activity == "running" and duration <=180 and last_activity != "running":
            if last_activity_duration + duration <= 180:
                cur_health += 3 * duration
            elif last_activity_duration + duration > 180:
                if duration <= 180 and last_activity == "resting":
                    cur_health += 3 * duration
                elif 180 - last_activity_duration >= 0:
                    cur_health += (((180 - last_activity_duration) * 3) + (last_activity_duration + duration - 180))
                elif 180 -last_activity_duration < 0:
                    cur_health += duration
        if activity == "running" and last_activity == "running":
            if last_activity_duration + duration <= 180:
                cur_health += 3 * duration
            elif last_activity_duration + duration > 180:
                if 180 - duration < 0:
                    cur_health += duration
                elif 180 - last_activity_duration >= 0:
                    cur_health += (((180 - last_activity_duration) * 3) + (last_activity_duration + duration - 180))
        elif activity == "running" and duration > 180 and last_activity != "running":
            cur_health += (duration-180) + 540
        elif activity == "running" and duration > 180 and last_activity == "running" and duration + last_activity_duration >= 180:
            cur_health += 540 + (last_activity_duration + duration - 180)
        elif activity == "textbooks":
            cur_health += 2 * duration
        elif activity == "resting":
            cur_health += 0
    else:
        print ('Not a valid activity.')

    if activity == "running":
        if cur_time - last_finished  >= 120 or last_activity == None: #user is not tired
            if last_activity != "running":
                if duration  <= 10:
                    cur_hedons += 2 * duration
                elif duration > 10:
                    cur_hedons += 20 - 2*(duration - 10)
            elif last_activity == "running":
                if duration  <= 10:
                    cur_hedons += 2 * duration
                elif duration > 10:
                    cur_hedons += 20 - 2*(last_activity_duration + duration - 10)
        elif  cur_time - last_finished < 120: # user is tired
            cur_hedons += -2* duration
        last_finished += duration

    elif activity == "textbooks":
        if cur_time - last_finished >= 120 or last_activity == None:
            if last_activity == "textbooks":
                if duration  <= 20:
                    cur_hedons += duration
                elif duration > 20:
                    cur_hedons += 20 -(last_activity_duration + duration - 20)
            elif last_activity != "textbooks":
                if duration  <= 20:
                    cur_hedons += duration
                elif duration > 20:
                    cur_hedons += 20 - (duration - 20)
        elif  cur_time - last_finished < 120: # user is tired
            cur_hedons += -2* duration
        last_finished += duration

    elif activity == "resting":
        cur_hedons += 0
    else:
        print("Not a valid activity.")

    # star bonus

    if star_history >= 3 and cur_time - star_start <= 120:
        bored_with_stars = True
        cur_hedons += 0
    elif activity == "running" and cur_star_activity == "running":
        if duration <= 10:
            cur_hedons += 3* duration
        elif duration > 10:
            cur_hedons += 3*10
    elif activity == "textbooks" and cur_star_activity == "textbooks":
        if duration <= 10:
            cur_hedons += 3 * duration
        elif duration > 10:
            cur_hedons += 3*10
    else:
        cur_hedons += 0

    if star_start == 0 and cur_star == 1:
        star_start += duration
    else:
        star_start += 0

    last_activity_duration = duration
    last_activity = activity
    cur_time += duration
    cur_star = 0
    cur_star_activity = None



def star_can_be_taken(activity):
    global last_activity
    global cur_star_activity
    if  cur_star_activity == activity:
        return True
    elif  cur_star_activity != activity:
        return False
    else:
        return False
def most_fun_activity_minute():
    global estimated_hedons_delta
    global last_activity
    global cur_time
    global last_finished

    if cur_star != 1:
        if 0 <= cur_time - last_finished < 120:
            if last_activity == "running" or last_activity == "textbooks" or last_activity == "resting":
                return "resting" # when user is tired, both textbooks and running give -2 hedons, making resting with 0 hedons higher than the others
            elif last_activity == "resting" or last_activity == None:
                return "running" # because running will always give the most hedons if user is not tired and have not done running for more than 10 minutes
        elif cur_time - last_finished >= 120 or cur_time == 0:
            if last_activity == "running":
                if last_activity_duration < 10:
                    estimated_hedons_delta = 2 # for running
                    return "running" # because running will always give the most hedons if user is not tired and have not done running for more than 10 minutes
                elif last_activity_duration >=10:
                    estimated_hedons_delta = -2 # for running
                    return "textbooks" # because running will start giving -2 hedons after 10 minutes, textbooks is the second most hedon activity
            elif last_activity == "textbooks":
                if last_activity_duration <20:
                    estimated_hedons_delta = 1 # for textbooks
                    return "running" # because running will always give the most hedons if user is not tired and have not done running for more than 10 minutes
                elif last_activity_duration >= 20:
                    estimated_hedons_delta = -1 # for textbooks
                    return "running" # because running will always give the most hedons if user is not tired and have not done running for more than 10 minutes
            elif last_activity == "resting" or last_activity == None:
                return "running" # because running will always give the most hedons if user is not tired and have not done running for more than 10 minutes
    elif cur_star == 1:
        if 0 <= cur_time - last_finished < 120:
            if cur_star_activity == "running":
                return "running"
            elif cur_star_activity == "textbooks":
                return "textbooks"
            else:
                return "????"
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
    pass


def estimate_health_delta(activity, duration):
    pass

################################################################################

initialize()
perform_activity("running", 1) # 3
offer_star("running")
perform_activity("resting", 240) # 0
perform_activity("running", 180) # 540
get_cur_health()
print(cur_health)

# THIS WILL BE THE FINAL SUBMISSION, YAY WE GOT IT TO WORK