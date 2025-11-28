#!/usr/bin/env python3
import rospy
from lab2.msg import Num

def talker():
    rospy.init_node('talker', anonymous=True)
    pub = rospy.Publisher('chatter', Num, queue_size=10)
    rate = rospy.Rate(10)

    while not rospy.is_shutdown():
        msg = Num()
        msg.num = 10
        pub.publish(msg)
        rate.sleep()

if __name__ == '__main__':
    talker()

