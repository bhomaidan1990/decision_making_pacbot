#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""
| author:
| Belal HMEDAN, 
| LIG lab/ Marvin Team, 
| France, 2022.
| PDDL Problem Handler.
"""
from itertools import permutations
import rospy
from std_msgs.msg import String
import json
import subprocess
import sys
import time
import threading

##========================
## Problem Handler Class |
##========================


class ProblemHandler:
    def __init__(self, path, pattern, arm):
        """
        Class problemHandler: Reads, Modifies, Writes the problem, and publishes the plan.
        ---
        Parameters:
        @param: path, string, the path to the problem.
        @param: arm, string, "left" or "right".
        ---
        Methods:
        @method: objectsGenerator, to generate the objects of the PDDL problem.
        @method: findUnderPos, to find the position under the given one.
        @method: initialStateGenerator, to generate the initial state of the PDDL problem.
        @method: orBlockGenerator, to generate the AND/OR disjunctions of the PDDL problem.
        @method: goalGenerator, to generate the goal state of the PDDL problem.
        @method: problemGenerator, to generate the PDDL problem.
        @method: removeBlock, to remove a block from the PDDL problem.
        @method: removePos, to remove a position from the PDDL problem.
        @method: updateState, to update the PDDL problem from the vision model.
        @method: getState, to read the vision model and call the updateState callback.
        @method: writePDDLProblem, to write the PDDL problem to the given path.
        @method: generatePDDLProblem, to generate and write the PDDL problem to the given path.
        @method: createAndSolveProblem, to generate the PDDL problem and call the solver to find the plan.
        @method: wait_process, threaded PDDL Planning to avoid blocking the publisher.
        @method: callPlanner, to call th eFast-Downward PDDL Planner.
        @method: accumulatePlan, to join the partial level plans into the holistic plan.
        """
        if path[-1] == "/":
            self.path = path
        else:
            self.path = path + "/"
        self.pattern = pattern
        self.arm = arm
        self._process_running = False
        """
        TODO: to load this pattern once dynamically from external json file.
        """
        self.levels = {
            0: {
                "white_cube": ["p_02_08_0", "p_05_11_0"],
                "red_cube": ["p_02_09_0", "p_06_13_0"],
                "yellow_cube": ["p_05_14_0"],
                "yellow_brick": ["p_03_11_0", "p_04_11_0"],
                "blue_brick": ["p_02_10_0", "p_02_11_0"],
                "red_brick": ["p_05_12_0", "p_05_13_0"],
            },
            1: {
                "white_cube": ["p_06_13_1"],
                "light_cube": ["p_02_09_1"],
                "olive_cube": ["p_05_12_1"],
                "yellow_brick": ["p_05_13_1", "p_05_14_1"],
                "blue_brick": ["p_02_10_1", "p_02_11_1"],
            },
            2: {
                "white_cube": ["p_02_09_2"],
                "blue_cube": ["p_05_13_2"],
                "light_cube": ["p_05_12_2"],
                "yellow_brick": ["p_02_10_2", "p_02_11_2"],
            },
            3: {
                "red_cube": ["p_05_13_3"],
                "blue_cube": ["p_02_10_3"],
                "olive_cube": ["p_02_11_3"],
            },
            4: {"red_cube": ["p_02_10_4"]},
        }
        self.occupied_positions = []
        """
        TODO: to load this pattern once dynamically from external json file.
        """
        if self.arm == "left":
            self.pattern_dict = {
                "simple": {
                    "white_cube": [["wc1", "wc2"], []],
                    "red_cube": [["rc1", "rc2"], []],
                    "yellow_cube": [["yc1"], []],
                    "yellow_brick": [["yb1"], []],
                    "blue_brick": [["bb2"], []],
                    "red_brick": [["rb2"], []],
                },
                "complex": {
                    "white_cube": [["wc2", "wc3", "wc4", "wc5"], []],
                    "red_cube": [["rc2", "rc3", "rc4", "rc5"], []],
                    "yellow_cube": [["yc1"], []],
                    "blue_cube": [["bc2"], []],
                    "light_cube": [["lc1", "lc2"], []],
                    "olive_cube": [["oc2", "oc3"], []],
                    "yellow_brick": [["yb2", "yb3", "yb4"], []],
                    "blue_brick": [["bb2", "bb3"], []],
                    "red_brick": [["rb2"], []],
                },
            }
        elif self.arm == "right":
            self.pattern_dict = {
                "simple": {
                    "white_cube": [["wc1", "wc2"], []],
                    "red_cube": [["rc1", "rc2"], []],
                    "yellow_cube": [["yc1"], []],
                    "yellow_brick": [["yb1"], []],
                    "blue_brick": [["bb1"], []],
                    "red_brick": [["rb1"], []],
                },
                "complex": {
                    "white_cube": [["wc1", "wc3", "wc4", "wc5"], []],
                    "red_cube": [["rc1", "rc3", "rc4", "rc5"], []],
                    "yellow_cube": [["yc1"], []],
                    "blue_cube": [["bc1"], []],
                    "light_cube": [["lc1", "lc2"], []],
                    "olive_cube": [["oc1", "oc3"], []],
                    "yellow_brick": [["yb1", "yb3", "yb4"], []],
                    "blue_brick": [["bb1", "bb3"], []],
                    "red_brick": [["rb1"], []],
                },
            }
        else:
            rospy.logerr(
                "Robot Arm shoud be 'left' or 'right', and not {} ".format(self.arm)
            )

        self.level_counter = 0
        self.max_level = False
        self.planning_level = 1
        self.problem = None
        self.predicates_map = {
            "wc": "white_cube",
            "rc": "red_cube",
            "yc": "yellow_cube",
            "bc": "blue_cube",
            "lc": "light_cube",
            "oc": "olive_cube",
            "yb": "yellow_brick",
            "bb": "blue_brick",
            "rb": "red_brick",
        }
        self.old_state = ""
        self.domain_path = self.path + "model/domain.pddl"
        self.problem_path = self.path + "model/problem.pddl"
        self.planner_path = self.path + "downward/fast-downward.py"
        self.plan_path = self.path + "model/plan.txt"
        cmd3 = ["rm", self.problem_path, self.plan_path]
        try:
            subprocess.run(cmd3, shell=False, stdout=subprocess.PIPE)
        except:
            pass
        self.getState()

    def objectsGenerator(self):
        """
        Function: objectsGenerator, to generate the objects of the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: objects, string, objects in PDDL problem format.
        """
        ## type : objects
        static_objects = [
            {"human": ["operator"]},
            {"robot": ["robot_arm"]},
            {"pos": ["platform"]},
        ]

        counter = 0
        ## Base
        objects = ["(:objects", "\n", ")\n"]

        ## Static Objects
        for dict in static_objects:
            for typ in dict:
                for obj in dict[typ]:
                    objects.insert(-1, "    " + obj + "\n")
                    counter += 1
                objects.insert(-1, "    - " + typ + "\n")

        ## Dynamic Objects
        for lego_type in self.pattern_dict[self.pattern]:
            ## Cube
            if lego_type[-4:] == "cube":
                ## Pos
                for pos in self.pattern_dict[self.pattern][lego_type][1]:
                    objects.insert(
                        objects.index("    - pos\n") - 1, "    " + pos + "\n"
                    )
                    counter += 1
                ## Cube
                for cub in self.pattern_dict[self.pattern][lego_type][0]:
                    objects.insert(-1, "    " + cub + "\n")
                    counter += 1
                objects.insert(-1, "    - " + lego_type + "\n")

            ## Brick
            elif lego_type[-5:] == "brick":
                ## Pos
                for brick in self.pattern_dict[self.pattern][lego_type][1]:
                    for pos in brick:
                        objects.insert(
                            objects.index("    - pos\n") - 1, "    " + pos + "\n"
                        )
                        counter += 1
                ## Brick
                for brk in self.pattern_dict[self.pattern][lego_type][0]:
                    objects.insert(-1, "    " + brk + "\n")
                    counter += 1
                objects.insert(-1, "    - " + lego_type + "\n")

        objects = " ".join(objects)
        # print("There are {} objects in this problem.".format(counter), '\n', objects)
        return objects

    def findUnderPos(self, pos):
        """
        Function: findUnderPos, to find the position under the given one.
        ---
        Parameters:
        @param: pos, string, given position, p_xx_yy_z.
        ---
        @return: under_pos, string, position under given one, p_xx_yy_z.
        """
        new_pos = pos[:-1]
        under_level = str(int(pos[-1]) - 1)
        under_pos = new_pos + under_level
        return under_pos

    def initialStateGenerator(self):
        """
        Function: initialStateGenerator, to generate the initial state of the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: initial_state, string, initial_state in PDDL problem format.
        """
        if self.pattern == "complex":
            if self.arm == "left":
                stock = {
                    "robot_arm": ["wc2", "rc2", "bc2", "oc2", "yb2", "bb2"],
                    "operator": [
                        "wc3",
                        "wc4",
                        "wc5",
                        "rc3",
                        "rc4",
                        "rc5",
                        "oc3",
                        "lc1",
                        "lc2",
                        "yc1",
                        "yb3",
                        "yb4",
                        "rb1",
                        "bb3",
                        "bc3",
                        "rb2",
                    ],
                }
            elif self.arm == "right":
                stock = {
                    "robot_arm": ["wc1", "rc1", "bc1", "oc1", "yb1", "bb1"],
                    "operator": [
                        "wc3",
                        "wc4",
                        "wc5",
                        "rc3",
                        "rc4",
                        "rc5",
                        "oc3",
                        "lc1",
                        "lc2",
                        "yc1",
                        "yb3",
                        "yb4",
                        "rb1",
                        "bb3",
                        "bc3",
                        "rb2",
                    ],
                }
            else:
                rospy.logerr(
                    "Robot Arm shoud be 'left' or 'right', and not {} ".format(self.arm)
                )
        elif self.pattern == "simple":
            if self.arm == "left":
                stock = {
                    "robot_arm": ["rb2", "bb2"],
                    "operator": ["wc1", "wc2", "rc1", "rc2", "yc1", "yb1"],
                }
            elif self.arm == "right":
                stock = {
                    "robot_arm": ["rb1", "bb1"],
                    "operator": ["wc1", "wc2", "rc1", "rc2", "yc1", "yb1"],
                }
            else:
                rospy.logerr(
                    "Robot Arm shoud be 'left' or 'right', and not {} ".format(self.arm)
                )
        else:
            rospy.logerr(
                "Pattern shoud be 'simple' or 'complex', and not {} ".format(
                    self.pattern
                )
            )

        ## Base
        initial_state = ["(:init", "\n", ")\n"]
        # print(self.pattern_dict[self.pattern])
        for color_index in self.pattern_dict[self.pattern]:
            ## Cube
            if color_index[-4:] == "cube":
                ## Pos
                for pos in self.pattern_dict[self.pattern][color_index][1]:
                    if not pos in self.occupied_positions:
                        initial_state.insert(-1, "    ( empty {} )".format(pos) + "\n")
                    if pos[-1] == "0":
                        initial_state.insert(
                            -1, "    ( under platform {} )".format(pos) + "\n"
                        )
                    else:
                        initial_state.insert(
                            -1,
                            "    ( under {} {} )".format(self.findUnderPos(pos), pos)
                            + "\n",
                        )
                ## Cube
                for cub in self.pattern_dict[self.pattern][color_index][0]:
                    for agent in stock:
                        if cub in stock[agent]:
                            initial_state.insert(
                                -1, "    ( in_stock {} {} )".format(cub, agent) + "\n"
                            )

            ## Brick
            elif color_index[-5:] == "brick":
                ## Pos
                for brick in self.pattern_dict[self.pattern][color_index][1]:
                    for pos in brick:
                        if not pos in self.occupied_positions:
                            initial_state.insert(
                                -1, "    ( empty {} )".format(pos) + "\n"
                            )
                        if pos[-1] == "0":
                            initial_state.insert(
                                -1, "    ( under platform {} )".format(pos) + "\n"
                            )
                        else:
                            initial_state.insert(
                                -1,
                                "    ( under {} {} )".format(
                                    self.findUnderPos(pos), pos
                                )
                                + "\n",
                            )
                ## Brick
                for brk in self.pattern_dict[self.pattern][color_index][0]:
                    for agent in stock:
                        if brk in stock[agent]:
                            initial_state.insert(
                                -1, "    ( in_stock {} {} )".format(brk, agent) + "\n"
                            )

        initial_state = " ".join(initial_state)
        # print(initial_state)
        return initial_state

    def orBlockGenerator(self, blocks, positions, typ="cube"):
        """
        Function: orBlockGenerator, to generate the AND/OR disjunctions of the PDDL problem.
        ---
        Parameters:
        @param: blocks, list of strings, ctn: color/type/id number
        @param: positions, list of strings, p_xx_yy_z.
        @param: type, string, cube/brick.
        ---
        @return: or_block, string, AND/OR disjunctions in PDDL problem format.
        """
        ## Base
        or_block = ["    (or\n", "\n", "    )\n"]

        if typ == "cube":
            for blk_set in permutations(blocks, len(positions)):
                and_block = ["        (and\n", "\n", "            )\n"]
                for idx, pos in enumerate(positions):
                    if not pos in self.occupied_positions:
                        and_block.insert(
                            -1,
                            "                ( cube_at {} {} )\n".format(
                                blk_set[idx], pos
                            ),
                        )
                and_block = " ".join(and_block)
                or_block.insert(-1, "    " + and_block)
        elif typ == "brick":
            for blk_set in permutations(blocks, len(positions)):
                and_block = ["        (and\n", "\n", "            )\n"]
                if len(blk_set) == 1:
                    for idx, pos in enumerate(positions):
                        if (not (pos[0] in self.occupied_positions)) and (
                            not (pos[1] in self.occupied_positions)
                        ):
                            or_block.insert(
                                -1,
                                "                ( brick_at {} {} {} )\n".format(
                                    blk_set[idx], pos[0], pos[1]
                                ),
                            )
                else:
                    for idx, pos in enumerate(positions):
                        if (not (pos[0] in self.occupied_positions)) and (
                            not (pos[1] in self.occupied_positions)
                        ):
                            and_block.insert(
                                -1,
                                "                ( brick_at {} {} {} )\n".format(
                                    blk_set[idx], pos[0], pos[1]
                                ),
                            )
                    and_block = " ".join(and_block)
                    or_block.insert(-1, "    " + and_block)
        if or_block != ["    (or\n", "\n", "    )\n"]:
            or_block = " ".join(or_block)
        else:
            or_block = ""
        return or_block

    def goalGenerator(self):
        """
        Function: goalGenerator, to generate the goal state of the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: goal_state, string, goal_state in PDDL problem format.
        """
        ## Base
        goal_state = ["(:goal\n (and", "\n", ")\n)"]

        for color_index in self.pattern_dict[self.pattern]:
            if len(self.pattern_dict[self.pattern][color_index][1]) > 0:
                ## Cube
                if color_index[-4:] == "cube":
                    if len(self.pattern_dict[self.pattern][color_index][0]) == 1:
                        if (
                            not self.pattern_dict[self.pattern][color_index][1][0]
                            in self.occupied_positions
                        ):
                            goal_state.insert(
                                -1,
                                "    ( cube_at {} {} )".format(
                                    self.pattern_dict[self.pattern][color_index][0][0],
                                    self.pattern_dict[self.pattern][color_index][1][0],
                                )
                                + "\n",
                            )
                    else:
                        ## permutations
                        goal_state.insert(
                            -1,
                            "    "
                            + self.orBlockGenerator(
                                self.pattern_dict[self.pattern][color_index][0],
                                self.pattern_dict[self.pattern][color_index][1],
                            ),
                        )

                ## Brick
                elif color_index[-5:] == "brick":
                    if len(self.pattern_dict[self.pattern][color_index][0]) == 1:
                        if (
                            not (
                                self.pattern_dict[self.pattern][color_index][1][0][0]
                                in self.occupied_positions
                            )
                        ) and (
                            not (
                                self.pattern_dict[self.pattern][color_index][1][0][1]
                                in self.occupied_positions
                            )
                        ):
                            goal_state.insert(
                                -1,
                                "    ( brick_at {} {} {} )".format(
                                    self.pattern_dict[self.pattern][color_index][0][0],
                                    self.pattern_dict[self.pattern][color_index][1][0][
                                        0
                                    ],
                                    self.pattern_dict[self.pattern][color_index][1][0][
                                        1
                                    ],
                                )
                                + "\n",
                            )
                    else:
                        ## permutations
                        goal_state.insert(
                            -1,
                            "    "
                            + self.orBlockGenerator(
                                self.pattern_dict[self.pattern][color_index][0],
                                self.pattern_dict[self.pattern][color_index][1],
                                typ="brick",
                            ),
                        )

        goal_state = " ".join(goal_state)
        return goal_state

    def problemGenerator(self):
        """
        Function: problemGenerator, to generate the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: None. {problem, string, problem in PDDL problem format}.
        """
        self.problem = None
        ## Base
        if self.pattern == "complex":
            problem = ["(define (problem complex)", "\n", "(:domain lego)", "\n", ")"]
        elif self.pattern == "simple":
            problem = ["(define (problem simple)", "\n", "(:domain lego)", "\n", ")"]
        else:
            print("Please choose correct pattern, simple or complex")
            return
        problem.insert(-1, self.objectsGenerator())
        problem.insert(-1, self.initialStateGenerator())
        problem.insert(-1, self.goalGenerator())

        problem = " ".join(problem)
        self.problem = problem

    def removeBlock(self, block):
        """
        Function: removeBlock, to remove a block from the PDDL problem.
        ---
        Parameters:
        @param: block, string, eg. 'rc1', 'bb2', etc.
        ---
        @return: None.
        """
        try:
            # Cube
            if block[1] == "c":
                for color_index in self.pattern_dict[self.pattern]:
                    if block in self.pattern_dict[self.pattern][color_index][0]:
                        self.pattern_dict[self.pattern][color_index][0].remove(block)
            # Brick
            elif block[1] == "b":
                for color_index in self.pattern_dict[self.pattern]:
                    # if(color_index[-5:]=="brick"):
                    if block in self.pattern_dict[self.pattern][color_index][0]:
                        self.pattern_dict[self.pattern][color_index][0].remove(block)

        except rospy.ROSException as e:
            rospy.logerr(e)

    def removePos(self, pos):
        """
        Function: removePos, to remove a position from the PDDL problem.
        ---
        Parameters:
        @param: pos. string, p_xx_yy_z, eg. p_02_08_0.
        ---
        @return: None.
        """
        try:
            for color_index in self.pattern_dict[self.pattern]:
                if pos in self.pattern_dict[self.pattern][color_index][1]:
                    self.pattern_dict[self.pattern][color_index][1].remove(pos)

        except rospy.ROSException as e:
            rospy.logerr(e)

    def updateState(self, data):
        """
        Function: updateState, to update the PDDL problem from the vision model.
        ---
        Parameters:
        @param: data, JSON string, vision model dictionary.
        ---
        @return: None
        """
        model = json.loads(data.data)
        """
        model = { "p_02_08": {"1": " b"}, "p_02_09": {"1": "w", "2": "r"}, "p_07_14": {}}
        """
        if model != self.old_state:
            rospy.logwarn("New Model\n")
            rospy.logwarn(model)
            self.old_state = model
            """
            1. loop non-empty model positions.
            2. any position from model in levels move the lev: {"type" : [list]} to temp.
            3. move back temps that are not in model
            4. start planing ;)
            """
            # Reset
            self.occupied_positions = []
            # Fill Non-Empty Positions
            for pos in model:
                if bool(model[pos]):
                    for z in model[pos]:
                        if (int(z) - self.planning_level == 0) and (
                            self.planning_level < 7
                        ):
                            self.planning_level += 1
                        pos_z = pos + "_" + str(int(z) - 1)
                        rospy.logwarn(
                            "z: {}, pos {} planning_level: {}".format(
                                int(z), pos_z, self.planning_level
                            )
                        )
                        self.occupied_positions.append(pos_z)
            rospy.logwarn("New Plan Request\n")
            rospy.logwarn(json.dumps(self.levels))
            self.level_counter = 0
            self.createAndSolveProblem()

        ## Publish Plan
        # cmd3 = ['rm', self.problem_path, self.plan_path]
        if self.plan:
            plan = json.dumps(self.plan)
            self.plan_pub.publish(plan)
            self.rate.sleep()
            # subprocess.run(cmd3, shell=False, stdout=subprocess.PIPE)
        else:
            rospy.logwarn("There is no Plan!\n")

    def getState(self):
        """
        Function: getState, to read the vision model and call the updateState callback.
        ---
        Parameters:
        @param: data, JSON string, vision model dictionary.
        ---
        @return: None
        """
        rospy.init_node("problem_formulator", anonymous=True)
        self.plan_pub = rospy.Publisher("plan", String, queue_size=10)
        self.rate = rospy.Rate(10)  # 10hz
        rospy.Subscriber("model", String, self.updateState)
        rospy.sleep(1)
        rospy.spin()

    def addLevel(self):
        """
        Function: addLevel, to add a level of blocks to the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        rospy.logwarn("Planning for Level: " + str(self.level_counter))
        for lego_type in self.levels[self.level_counter]:
            if lego_type[-4:] == "cube":
                for pos in self.levels[self.level_counter][lego_type]:
                    if not (pos in self.pattern_dict[self.pattern][lego_type][1]):
                        self.pattern_dict[self.pattern][lego_type][1].append(pos)
            else:
                if not (
                    self.levels[self.level_counter][lego_type]
                    in self.pattern_dict[self.pattern][lego_type][1]
                ):
                    self.pattern_dict[self.pattern][lego_type][1].append(
                        self.levels[self.level_counter][lego_type]
                    )

        if self.pattern == "simple":
            self.max_level = True
        else:
            self.level_counter += 1
            if self.level_counter == 5:
                self.max_level = True

    def writePDDLProblem(self):
        """
        Function: writePDDLProblem, to write the PDDL problem to the given path.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        with open(self.problem_path, "w") as pddl_file:
            pddl_file.write(self.problem)

    def generatePDDLProblem(self):
        """
        Function: generatePDDLProblem, to generate and write the PDDL problem to the given path.
        ---
        Parameters:
        @param: None.
        ---
        @return: bool, true if the max planning level is not reached, false otherwise.
        """
        if not self.max_level:
            self.addLevel()
            self.problemGenerator()
            return True
        else:
            print("Max Level has already been reached!!")
            return False

    def createAndSolveProblem(self):
        """
        Function: createAndSolveProblem, to generate the PDDL problem and call the solver to find the plan.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        self.plan = []
        ## Loop all levels
        rospy.logwarn("Level Counter: " + str(self.level_counter))
        rospy.logwarn("Planning Level: " + str(self.planning_level))
        self.tic = time.time()
        while (not self.max_level) and (self.level_counter < self.planning_level):
            self.generatePDDLProblem()
            self.writePDDLProblem()
            self.callPlanner()

    def wait_process(self):
        """
        Function: wait_process, threaded PDDL Planning to avoid blocking the publisher.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        while self.p.poll() is None:
            rospy.logwarn("Planner is Sleeping...")
            time.sleep(0.5)
        self._process_running = False
        cmd2 = ["cat", self.plan_path]
        result2 = subprocess.run(cmd2, shell=False, stdout=subprocess.PIPE)
        partial_plan = result2.stdout.decode("utf-8")
        # print("\nraw output:\n------\n", output)
        self.accumulatePlan(partial_plan)
        self.toc = time.time()
        rospy.logwarn(
            "Planning_time for Level {} is: {} seconds".format(
                self.level_counter - 1, round(self.toc - self.tic, 3)
            )
        )
        self.tic = self.toc

    def callPlanner(self):
        """
        Function: callPlanner, to call th eFast-Downward PDDL Planner.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        search_options = "lama-first"
        ## Call Planner
        cmd = [
            "python3",
            self.planner_path,
            "--alias",
            search_options,
            "--plan-file",
            self.plan_path,
            self.domain_path,
            self.problem_path,
        ]
        cmd2 = ["cat", self.plan_path]
        if not self._process_running:
            self.p = subprocess.Popen(cmd, shell=False, stdout=subprocess.PIPE)
            self._process_running = True
            threading.Thread(target=self.wait_process).start()
            result2 = subprocess.run(cmd2, shell=False, stdout=subprocess.PIPE)
            partial_plan = result2.stdout.decode("utf-8")
            # print("\nraw output:\n------\n", output)
            self.accumulatePlan(partial_plan)
            self.toc = time.time()
            rospy.logwarn(
                "Planning_time for Level {} is: {} seconds".format(
                    self.level_counter - 1, round(self.toc - self.tic, 3)
                )
            )
            self.tic = self.toc

    def accumulatePlan(self, part_plan):
        """
        Function: accumulatePlan, to join the partial level plans into the holistic plan.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        # Loop Plan Actions
        for action in part_plan.splitlines()[:-1]:
            splitted_action = action.split()[1:-1]
            assigned = False
            if not splitted_action in self.plan:
                #  Check that this Lego is not assigned already
                for action in self.plan:
                    if splitted_action[1] in action:
                        # rospy.loginfo(str(action))
                        # rospy.loginfo(str(splitted_action[1]))
                        assigned = True
                if not assigned:
                    self.plan.append(splitted_action)
        rospy.logwarn(self.plan)


########################################################

if __name__ == "__main__":
    try:
        ph_ = ProblemHandler(sys.argv[1], sys.argv[2], sys.argv[3])

    except rospy.ROSInterruptException:
        pass
