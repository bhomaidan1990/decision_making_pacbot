;-----------------------
;   Lego domain (3D)   |
;-----------------------
(define
    (domain lego)
    ;-------------------
    ;   Requirements   |
    ;-------------------
    (:requirements 
        :strips ; add delete effects.
        :typing ; add types.
        :negative-preconditions ; add negative preconditions.
        :action-costs ; add costs for the action.
        :disjunctive-preconditions
    )
    ;----------------
    ;   Types       |
    ;----------------
    (:types
        red_cube     - cubeD
        blue_cube    - cubeB
        yellow_cube  - cubeB
        white_cube   - cubeB
        red_brick    - brickD
        blue_brick   - brickB
        yellow_brick - brickB
        cubeB        - cube
        cubeD        - cube
        brickD       - brick
        brickB       - brick
        cube         - lego
        brick        - lego
        lego         - object
        robot        - agent
        human        - agent 
        agent        - object
        pos          - object
    )
    ;-------------------------------------------------------------------------
    ;                          Predicates                                    |
    ;-------------------------------------------------------------------------
    (:predicates
        (in_stock ?x - lego ?a - agent)
        (cube_at  ?c - cube  ?p - pos)
        (brick_at ?b - brick ?p1 ?p2 - pos)
        (empty ?p - pos)
        (under ?p1 ?p2 - pos)
    )
    ;------------------------------------------------------------------------
    ;                          Functions                                    |
    ;------------------------------------------------------------------------
    (:functions 
        (total-cost) - number ) 

    ;------------------------------------------------------------------------
    ;                          Actions                                      |
    ;------------------------------------------------------------------------
    ;;
    (:action pick_place_cube_human
    :parameters (?h - human ?c - cubeB ?p ?p0 - pos)
    :precondition 
        (and
            (in_stock ?c  ?h)
            (empty ?p)
            (under ?p0 ?p)
            (not (empty ?p0))
        )
    :effect
        (and
            (not (in_stock ?c  ?h))
            (cube_at  ?c ?p)
            (not (empty ?p))
<<<<<<< HEAD
<<<<<<<< HEAD:ros_planning/model/domain_new.pddl
            (increase (total-cost) 0)
========
            (increase (total-cost) 1)
>>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321:ros_planning/model/domain_old.pddl
=======
            (increase (total-cost) 1)
>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321
        )
    )
    ;;
    (:action pick_place_brick_human
    :parameters (?h - human ?b - brickB ?p1 ?p2 ?p01 ?p02 - pos)
    :precondition 
        (and
            (in_stock ?b  ?h)
            (empty ?p1)
            (empty ?p2)
            (under ?p01 ?p1)
            (under ?p02 ?p2)
            (not (empty ?p01))
            (not (empty ?p02))
        )
    :effect
        (and
            (not (in_stock ?b  ?h))
            (brick_at  ?b ?p1 ?p2)
            (not (empty ?p1))
            (not (empty ?p2))
<<<<<<< HEAD
<<<<<<<< HEAD:ros_planning/model/domain_new.pddl
            (increase (total-cost) 0)
========
            (increase (total-cost) 1)
>>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321:ros_planning/model/domain_old.pddl
=======
            (increase (total-cost) 1)
>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321
        )
    )
    ;;
    (:action pick_place_cube_robot
    :parameters (?r - robot ?c - cubeB ?p ?p0 - pos)
    :precondition 
        (and
            (in_stock ?c  ?r)
            (empty ?p)
            (under ?p0 ?p)
            (not (empty ?p0))
        )
    :effect
        (and
            (not (in_stock ?c  ?r))
            (cube_at  ?c ?p)
            (not (empty ?p))
<<<<<<< HEAD
            (increase (total-cost) 3)
=======
            (increase (total-cost) 0)
>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321
        )
    )
    ;;
    (:action pick_place_brick_robot
    :parameters (?r - robot ?b - brickB ?p1 ?p2 ?p01 ?p02 - pos)
    :precondition 
        (and
            (in_stock ?b  ?r)
            (empty ?p1)
            (empty ?p2)
            (under ?p01 ?p1)
            (under ?p02 ?p2)
            (not (empty ?p01))
            (not (empty ?p02))
        )
    :effect
        (and
            (not (in_stock ?b  ?r))
            (brick_at  ?b ?p1 ?p2)
            (not (empty ?p1))
            (not (empty ?p2))
<<<<<<< HEAD
            (increase (total-cost) 3)
=======
            (increase (total-cost) 0)
>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321
        )
    )


    ; Added part to manage the dangerous blocks and bricks
    (:action pick_place_cube_human_dangerous
    :parameters (?h - human ?c - cubeD ?p ?p0 - pos)
    :precondition 
        (and
            (in_stock ?c  ?h)
            (empty ?p)
            (under ?p0 ?p)
            (not (empty ?p0))
        )
    :effect
        (and
            (not (in_stock ?c  ?h))
            (cube_at  ?c ?p)
            (not (empty ?p))
<<<<<<< HEAD
            (increase (total-cost) 20)
=======
            (increase (total-cost) 10)
>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321
        )
    )
    ;;
    (:action pick_place_brick_human_dangerous
    :parameters (?h - human ?b - brickD ?p1 ?p2 ?p01 ?p02 - pos)
    :precondition
        (and
            (in_stock ?b  ?h)
            (empty ?p1)
            (empty ?p2)
            (under ?p01 ?p1)
            (under ?p02 ?p2)
            (not (empty ?p01))
            (not (empty ?p02))
        )
    :effect
        (and
            (not (in_stock ?b  ?h))
            (brick_at  ?b ?p1 ?p2)
            (not (empty ?p1))
            (not (empty ?p2))
<<<<<<< HEAD
            (increase (total-cost) 20)
=======
            (increase (total-cost) 10)
>>>>>>> 7c5665828816ede95076b6ccc7784cb2f8146321
        )
    )


    ;;;;;

    (:action pick_place_cube_robot_dangerous
    :parameters (?r - robot ?c - cubeD ?p ?p0 - pos)
    :precondition 
        (and
            (in_stock ?c  ?r)
            (empty ?p)
            (under ?p0 ?p)
            (not (empty ?p0))
        )
    :effect
        (and
            (not (in_stock ?c  ?r))
            (cube_at  ?c ?p)
            (not (empty ?p))
            (increase (total-cost) 2)
        )
    )
    ;;
    (:action pick_place_brick_robot_dangerous
    :parameters (?r - robot ?b - brickD ?p1 ?p2 ?p01 ?p02 - pos)
    :precondition 
        (and
            (in_stock ?b  ?r)
            (empty ?p1)
            (empty ?p2)
            (under ?p01 ?p1)
            (under ?p02 ?p2)
            (not (empty ?p01))
            (not (empty ?p02))
        )
    :effect
        (and
            (not (in_stock ?b  ?r))
            (brick_at  ?b ?p1 ?p2)
            (not (empty ?p1))
            (not (empty ?p2))
            (increase (total-cost) 2)
        )
    )
)