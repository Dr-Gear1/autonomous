#!/usr/bin/env python3
import rospy
from lab2.msg import Num

def callback(data):
    print("I heard " + str(data.num))

def listener():
    rospy.init_node('listener', anonymous=True)
    rospy.Subscriber("chatter", Num, callback)
    rospy.spin()

if __name__ == '__main__':
    listener()

