# Lab 03 Exercise 5: Race Overtake Detector

def find_position(checkpoint,car_num):
    return checkpoint.index(car_num)

def did_overtake(checkpoint_1, checkpoint_2, car1, car2):
    was_behind1 = find_position(checkpoint_1, car1)
    is_ahead1 = find_position(checkpoint_1, car2)

    was_behind2 = find_position(checkpoint_2, car1) 
    is_ahead2 = find_position(checkpoint_2, car2)

    if was_behind1 > was_behind2 and is_ahead1 < is_ahead2:
        return True
    else: 
        return False
    

