# Lab 03 Exercise 1: Pixel Brightness Checker

def count_bright_spots(pixel):

    count = 0

    for i in range (1,len(pixel)-1):
        if pixel[i] > pixel[i-1] and  pixel[i] > pixel[i+1]:
            count +=1

    return count





