#!/usr/bin/python3
# -*- coding: utf-8 -*-

'''
| author:
| Belal HMEDAN, 
| LIG lab/ Marvin Team, 
| France, 2022.
| PDDL Plan Publisher.
'''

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

    def readScene(self):
        """
        
        """
        pass

    def createProblem(self):
        """
        
        """
        pass

    def callPlanner(self):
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