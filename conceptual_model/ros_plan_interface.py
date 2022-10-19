#!/usr/bin/python3
# -*- coding: utf-8 -*-

'''
| author:
| Belal HMEDAN, 
| LIG lab/ Marvin Team, 
| France, 2022.
| PDDL Plan Publisher.
'''
import rospy
from std_msgs.msg import String
import json

class PDDLPlanPublisher:
    def __init__(self, path, pattern):
        """
        Class PDDLPlanPublisher: to call the planner and publish the plan as ROS Message.
        ---
        Parameters:
        @param: path, string, the path to save the problem.pddl file.
        @param: pattern, string, either simple, or complex.
        """
        self.path = path
        self.pattern = pattern
        self.plan_pub = rospy.Publisher("plan", String, queue_size=10)

    def sceneFormatter(self, data):
        """
        Function sceneFormatter, to interface the vision module with the planner.
        ---
        Paramrters:
        @param: data, String, discrete vision representation.
        ---
        @return: None
        """
        ## Read Model Data
        self.model = json.loads(data.data)

    def readScene(self):
        """
        
        """
        rospy.init_node('ros_plan_interface', anonymous=True)
        rospy.Subscriber('model', String, self.sceneFormatter)
        rospy.sleep(1)
        rospy.spin()

    def createProblem(self):
        """
        
        """
        pass

    def callPlanner(self):
        """
        
        """
        pass
    
    def accumulatePlan(self):
        """
        
        """
        pass
    
    def interpretPlan(self):
        """
        
        """
        pass

    def publishPlan(self):
        """
        
        """
        pass