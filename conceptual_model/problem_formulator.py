#!/usr/bin/python3
# -*- coding: utf-8 -*-

'''
| author:
| Belal HMEDAN, 
| LIG lab/ Marvin Team, 
| France, 2022.
| PDDL Problem Formulator.
'''

##===========================
## Problem Formulator Class |
##===========================
from itertools import permutations

class problem_formulator(object):

    def __init__(self, path, pattern="complex"):
        """
        Class problem_formulator: to formulate PDDL problem dynamically.
        ---
        Parameters:
        @param: path, string, the path to save the problem.pddl file.
        @param: pattern, string, either simple, or complex.
        """
        self.path = path
        self.pattern = pattern
        self.pattern_dict = {
            "simple" : {
                "white_cube"   : [["wc1", "wc2"], []],
                "red_cube"     : [["rc1", "rc2"], []],
                "yellow_cube"  : [["yc1"], []],
                "yellow_brick" : [["yb1"], []],
                "blue_brick"   : [["bb1"], []],
                "red_brick"    : [["rb1"], []]
            },
            "complex": {
                "white_cube"   : [["wc1", "wc2", "wc3", "wc4"], []],
                "red_cube"     : [["rc1", "rc2", "rc3", "rc4"], []],
                "yellow_cube"  : [["yc1"], []],
                "blue_cube"    : [["bc1", "bc2"], []],
                "light_cube"   : [["lc1", "lc2"], []],
                "olive_cube"   : [["oc1", "oc2"], []],
                "yellow_brick" : [["yb1", "yb2", "yb3"], []],
                "blue_brick"   : [["bb1", "bb2"], []],
                "red_brick"    : [["rb1"], []]
            }
        }
        self.level_counter = 0
        self.max_level = False 
        self.problem = None

    def objects_generator(self):
        """
        Function: objects_generator, to generate the objects of the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: objects, string, objects in PDDL problem format.
        """
        ## type : objects
        static_objects = [
            {"human" : ["operator"]},
            {"robot" : ["robot_arm"]},
            {"pos"   : ["platform"]}
        ]

        counter = 0
        ## Base
        objects = ["(:objects","\n",")\n"]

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
            if(lego_type[-4:]=="cube"):
                ## Pos
                for pos in self.pattern_dict[self.pattern][lego_type][1]:
                    objects.insert(objects.index("    - pos\n")-1, "    " + pos + "\n")
                    counter += 1
                ## Cube
                for cub in self.pattern_dict[self.pattern][lego_type][0]:
                    objects.insert(-1, "    " + cub + "\n")
                    counter += 1
                objects.insert(-1, "    - " + lego_type + "\n")
                

            ## Brick
            elif(lego_type[-5:]=="brick"):
                ## Pos
                for brick in self.pattern_dict[self.pattern][lego_type][1]:
                    for pos in brick:
                        objects.insert(objects.index("    - pos\n")-1, "    " + pos + "\n")
                        counter += 1
                ## Brick
                for brk in self.pattern_dict[self.pattern][lego_type][0]:
                    objects.insert(-1, "    " + brk + "\n")
                    counter += 1
                objects.insert(-1, "    - " + lego_type + "\n")
        
        objects = ' '.join(objects)
        # print("There are {} objects in this problem.".format(counter), '\n', objects)
        return objects

    def find_under_pos(self, pos):
        """
        Function: find_under_pos, to find the position under the given one.
        ---
        Parameters:
        @param: pos, string, given position, p_xx_yy_z.
        ---
        @return: under_pos, string, position under given one, p_xx_yy_z.
        """
        new_pos = pos[:-1]
        under_level = str( int(pos[-1]) - 1)
        under_pos = new_pos + under_level
        return under_pos

    def initial_state_generator(self):
        """
        Function: initial_state_generator, to generate the initial state of the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: initial_state, string, initial_state in PDDL problem format.
        """
        stock = {
            "robot_arm" : ["wc1", "rc1", "bc1", "oc1", "yb1", "bb1"],
            "operator"  : ["wc2", "wc3", "wc4", "rc2", "rc3", "rc4", "bc2", "oc2", "lc1", "lc2", "yc1", "yb2", "yb3", "bb2", "rb1"]
        }
        ## Base
        initial_state = ["(:init","\n",")\n"]      
            
        for color_index in self.pattern_dict[self.pattern]:
            ## Cube
            if(color_index[-4:]=="cube"):
                ## Pos
                for pos in self.pattern_dict[self.pattern][color_index][1]:
                    initial_state.insert(-1, "    ( empty {} )".format(pos) + "\n")
                    if(pos[-1]=='0'):
                        initial_state.insert(-1, "    ( under platform {} )".format(pos) + "\n")
                    else:
                        initial_state.insert(-1, "    ( under {} {} )".format(self.find_under_pos(pos), pos) + "\n")
                ## Cube
                for cub in self.pattern_dict[self.pattern][color_index][0]:
                    for agent in stock:
                        if cub in stock[agent]:
                            initial_state.insert(-1, "    ( in_stock {} {} )".format(cub, agent) + "\n")
                
            ## Brick
            elif(color_index[-5:]=="brick"):
                ## Pos
                for brick in self.pattern_dict[self.pattern][color_index][1]:
                    for pos in brick:
                        initial_state.insert(-1, "    ( empty {} )".format(pos) + "\n")
                        if(pos[-1]=='0'):
                            initial_state.insert(-1, "    ( under platform {} )".format(pos) + "\n")
                        else:
                            initial_state.insert(-1, "    ( under {} {} )".format(self.find_under_pos(pos), pos) + "\n")
                ## Brick
                for brk in self.pattern_dict[self.pattern][color_index][0]:
                    for agent in stock:
                        if brk in stock[agent]:
                            initial_state.insert(-1, "    ( in_stock {} {} )".format(brk, agent) + "\n")


        initial_state = ' '.join(initial_state)
        # print(initial_state)
        return initial_state

    def or_block_generator(self, blocks, positions, typ="cube"):
        """
        Function: block_generator, to generate the AND/OR disjunctions of the PDDL problem.
        ---
        Parameters:
        @param: blocks, list of strings, ctn: color/type/id number
        @param: positions, list of strings, p_xx_yy_z.
        @param: type, string, cube/brick.
        ---
        @return: or_block, string, AND/OR disjunctions in PDDL problem format.
        """
        ## Base
        or_block = ["    (or\n","\n","    )\n"]

        if(typ=="cube"):
            for blk_set in permutations(blocks, len(positions)):
                and_block = ["        (and\n","\n","            )\n"]
                for idx, pos in enumerate(positions):
                     and_block.insert(-1, "                ( cube_at {} {} )\n".format(blk_set[idx], pos))
                and_block = ' '.join(and_block)
                or_block.insert(-1, "    "+and_block)
        elif(typ=="brick"):
            for blk_set in permutations(blocks, len(positions)):
                and_block = ["        (and\n","\n","            )\n"]
                for idx, pos in enumerate(positions):
                     and_block.insert(-1, "                ( brick_at {} {} {} )\n".format(blk_set[idx], pos[0], pos[1]))
                and_block = ' '.join(and_block)
                or_block.insert(-1, "    "+and_block)
        or_block = ' '.join(or_block)
        return or_block

    def goal_generator(self):
        """
        Function: goal_generator, to generate the goal state of the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: goal_state, string, goal_state in PDDL problem format.
        """
        ## Base
        goal_state = ["(:goal\n (and","\n",")\n)"]

        for color_index in self.pattern_dict[self.pattern]:
            if(len(self.pattern_dict[self.pattern][color_index][1]) > 0):
                ## Cube
                if(color_index[-4:]=="cube"):
                    if(len(self.pattern_dict[self.pattern][color_index][0])==1):
                        goal_state.insert(-1, "    ( cube_at {} {} )".format(self.pattern_dict[self.pattern][color_index][0][0], self.pattern_dict[self.pattern][color_index][1][0]) + "\n")
                    else:
                        ## permutations 
                        goal_state.insert(-1, "    "+self.or_block_generator(self.pattern_dict[self.pattern][color_index][0], self.pattern_dict[self.pattern][color_index][1]))

                ## Brick
                elif(color_index[-5:]=="brick"):
                    if(len(self.pattern_dict[self.pattern][color_index][0])==1):
                        goal_state.insert(-1, "    ( brick_at {} {} {} )".format(self.pattern_dict[self.pattern][color_index][0][0], self.pattern_dict[self.pattern][color_index][1][0][0],  self.pattern_dict[self.pattern][color_index][1][0][1]) + "\n")
                    else:
                        ## permutations 
                        goal_state.insert(-1, "    "+self.or_block_generator(self.pattern_dict[self.pattern][color_index][0], self.pattern_dict[self.pattern][color_index][1], typ="brick"))

        goal_state = ' '.join(goal_state)
        return goal_state

    def problem_generator(self):
        """
        Function: problem_generator, to generate the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: None. {problem, string, problem in PDDL problem format}.
        """
        ## Base
        if(self.pattern=="complex"):
            problem = ["(define (problem complex)", "\n","(:domain lego)","\n",")"]
        elif(self.pattern=="simple"):
            problem = ["(define (problem simple)", "\n","(:domain lego)","\n",")"]
        else:
            print("Please choose correct pattern, simple or complex")
            return
        problem.insert(-1, self.objects_generator())
        problem.insert(-1, self.initial_state_generator())
        problem.insert(-1, self.goal_generator())

        problem = ' '.join(problem)
        self.problem = problem

    def remove_block_pos(self, block, pos):
        """
        Function: remove_block_pos, to remove a block and/or a position from the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: problem, string, problem in PDDL problem format.
        """
        try:
            if(block[1]=="c"):
                for color_index in  self.pattern_dict[self.pattern]:
                    if block in self.pattern_dict[self.pattern][color_index][0]:
                        self.pattern_dict[self.pattern][color_index][0].remove(block)
                    if pos in self.pattern_dict[self.pattern][color_index][1]:
                        self.pattern_dict[self.pattern][color_index][1].remove(pos)
            elif(block[1]=="b"):
                for color_index in self.pattern_dict[self.pattern]:
                    if(color_index[-5:]=="brick"):
                        if block in self.pattern_dict[self.pattern][color_index][0]:
                            self.pattern_dict[self.pattern][color_index][0].remove(block)
                        if pos in self.pattern_dict[self.pattern][color_index][1]:
                            self.pattern_dict[self.pattern][color_index][1].remove(pos)

        except Exception as e:
            print(e)

    def add_level(self):
        """
        Function: add_level, to add a level of blocks to the PDDL problem.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        levels = {
            0 : {
                "white_cube"   : ["p_02_08_0", "p_05_11_0"],
                "red_cube"     : ["p_02_09_0", "p_06_13_0"],
                "yellow_cube"  : ["p_05_14_0"],
                "yellow_brick" : ["p_03_11_0", "p_04_11_0"],
                "blue_brick"   : ["p_02_10_0", "p_02_11_0"],
                "red_brick"    : ["p_05_12_0", "p_05_13_0"]
            },
            1 : {
                "white_cube"   : ["p_06_13_1"],
                "light_cube"   : ["p_02_09_1"],
                "olive_cube"   : ["p_05_12_1"],
                "yellow_brick" : ["p_05_13_1", "p_05_14_1"],
                "blue_brick"   : ["p_02_10_1", "p_02_11_1"]
            },
            2 : {
                "white_cube"   : ["p_02_09_2"],
                "blue_cube"    : ["p_05_13_2"],
                "light_cube"   : ["p_05_12_2"],
                "yellow_brick" : ["p_02_10_2", "p_02_11_2"]
            },
            3 : {
                "red_cube"     : ["p_05_13_3"],
                "blue_cube"    : ["p_02_10_3"],
                "olive_cube"   : ["p_02_11_3"]
            },
            4 : {
                "red_cube"     : ["p_02_10_4"]
            }
        }

        for lego_type in levels[self.level_counter]:
            if(lego_type[-4:]=="cube"):
                for pos in levels[self.level_counter][lego_type]:
                    self.pattern_dict[self.pattern][lego_type][1].append(pos)
            else:
                self.pattern_dict[self.pattern][lego_type][1].append(levels[self.level_counter][lego_type])
        
        if(self.pattern=="simple"):
            self.max_level = True
        else:
            self.level_counter += 1
            if(self.level_counter==5):
                self.max_level = True

    def write_pddl_problem(self):
        """
        Function: write_pddl_problem, to write the PDDL problem to the given path.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        if(self.pattern == "simple"):
            with open(self.path + "simple_problem_.pddl", "w") as pddl_file:
                pddl_file.write(self.problem)
        else:
            with open(self.path + "complex_problem_.pddl", "w") as pddl_file:
                pddl_file.write(self.problem)

    def generate_pddl_problem(self):
        """
        Function: generate_pddl_problem, to generate and write the PDDL problem to the given path.
        ---
        Parameters:
        @param: None.
        ---
        @return: None.
        """
        if(not self.max_level):
            self.add_level()
            self.problem_generator()
            # self.write_pddl_problem()
        else:
            print("Max Level has already been reached!!")

##=============================================================

# pF_ = problem_formulator(
#     path="G:/PhD/git/Framework/decision_making_pacbot/conceptual_model/problems/", 
#     pattern="complex"
#     )
# pF_.generate_pddl_problem()
# pF_.generate_pddl_problem() ## Second Level
# pF_.write_pddl_problem()