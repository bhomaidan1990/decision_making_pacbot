#!/usr/bin/python3
# -*- coding: utf-8 -*-

'''
| author:
| Belal HMEDAN, 
| LIG lab/ Marvin Team, 
| France, 2022.
| Test Publisher.
'''

import rospy
from std_msgs.msg import String
import json

def test_pub(map, pat):
    """
    
    """
    msg_to_pub = map[pattern]
    msg = json.dumps(msg_to_pub)
    rospy.init_node('test_pub', anonymous=True)
    rate = rospy.Rate(10) # 10hz
    pattern_pub = rospy.Publisher("pattern", String, queue_size=10)
    lego_pub = rospy.Publisher("lego_map", String, queue_size=10)
    while not rospy.is_shutdown():
        pattern_pub.publish(pat)
        lego_pub.publish(msg)
        rate.sleep()

########################################################

if __name__ == "__main__":
    try:
        pattern = "complex"
        lego_map = {
            "simple" : {
                "wc1":["p_08_08", 1],
                "wc2":["p_09_08", 1],
                "rc1":["p_08_10", 1], 
                "rc2":["p_09_10", 1],
                "yc1":["p_09_12", 1],
                "yb1":["p_08_12", "p_08_13", 1, False],
                "bb1":["p_00_00", "p_00_01", 1, False],
                "bb2":["p_00_21", "p_00_22", 1, False],
                "rb1":["p_02_00", "p_02_01", 1, False],
                "rb2":["p_02_21", "p_02_22", 1, False]
            },
            "complex": {
                "wc1":["p_00_03", 1],
                "wc2":["p_00_19", 1],
                "wc3":["p_08_07", 1],
                "wc4":["p_09_07", 1],
                "wc5":["p_10_07", 1],
                "rc1":["p_04_01", 1],
                "rc2":["p_04_21", 1],
                "rc3":["p_09_09", 1],
                "rc4":["p_10_09", 1],
                "rc5":["p_09_10", 1],
                "yc1":["p_10_12", 1],
                "bc1":["p_02_03", 1], 
                "bc2":["p_02_19", 1],
                "bc3":["p_09_04", 1],
                "lc1":["p_08_15", 1], 
                "lc2":["p_09_15", 1],
                "oc1":["p_00_05", 1], 
                "oc2":["p_00_17", 1],
                "oc3":["p_08_17", 1],
                "yb1":["p_00_00", "p_00_01", 1, False], 
                "yb2":["p_00_21", "p_00_22", 1, False], 
                "yb3":["p_08_12", "p_08_13", 1, False],
                "yb4":["p_09_12", "p_09_13", 1, False],
                "bb1":["p_02_00", "p_02_01", 1, False], 
                "bb2":["p_02_21", "p_02_22", 1, False],
                "bb3":["p_08_04", "p_08_05", 1, False],
                "rb1":["p_08_09", "p_08_10", 1, False]
            }
        }
        test_pub(lego_map, pattern)

    except rospy.ROSInterruptException:
        pass
