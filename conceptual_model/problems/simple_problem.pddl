(define (problem simple)
    (:domain lego)
    (:objects
        operator   - human
        robot_arm  - robot
        wc1 wc2    - white_cube
        rc1 rc2    - red_cube
        yc1        - yellow_cube
        yb1        - yellow_brick
        bb1        - blue_brick
        rb1        - red_brick
        ;
        platform p_02_08_0 p_02_09_0 p_02_10_0 p_02_11_0 p_03_11_0 
        p_04_11_0 p_05_11_0 p_05_12_0 p_05_13_0 p_05_14_0 p_06_13_0  - pos
        ;-----------------------------------------------------
        ; 22 objects in Total: 2 agents, 12 Pos, 8 Blocks    |
        ;-----------------------------------------------------
    )
    (:init
        ;; Robot Stock
        (in_stock yb1 robot_arm)
        (in_stock bb1 robot_arm)
        ;; Human Stock
        (in_stock wc1 operator)
        (in_stock rc1 operator)
        (in_stock wc2 operator)
        (in_stock rc2 operator)
        (in_stock yc1 operator)
        (in_stock rb1 operator)
        ;; Assembly Zone
        (empty p_02_08_0)
        (empty p_02_09_0)
        (empty p_02_10_0)
        (empty p_02_11_0)
        (empty p_03_11_0)
        (empty p_04_11_0)
        (empty p_05_11_0)
        (empty p_05_12_0)
        (empty p_05_13_0)
        (empty p_05_14_0)
        (empty p_06_13_0)
        ;; Z - Level
        (under platform p_02_08_0)
        (under platform p_02_09_0)
        (under platform p_02_10_0)
        (under platform p_02_11_0)
        (under platform p_03_11_0)
        (under platform p_04_11_0)
        (under platform p_05_11_0)
        (under platform p_05_12_0)
        (under platform p_05_13_0)
        (under platform p_05_14_0)
        (under platform p_06_13_0)
    )
    (:goal 
       (and
        ;    White
            (or
                (and 
                    ( cube_at wc1 p_02_08_0 ) 
                    ( cube_at wc2 p_05_11_0 ) 
                )
                (and 
                    ( cube_at wc2 p_02_08_0 ) 
                    ( cube_at wc1 p_05_11_0 )                     
                )
            )
            ;; Red
            (or
                (and 
                    ( cube_at rc1 p_02_09_0 ) 
                    ( cube_at rc2 p_06_13_0 )                   
                )
                (and 
                    ( cube_at rc2 p_02_09_0 ) 
                    ( cube_at rc1 p_06_13_0 )                    
                )
            )
            (brick_at rb1 p_05_12_0 p_05_13_0 )
            ; ;; Blue
            ( brick_at bb1 p_02_10_0 p_02_11_0 )

            ;; Yellow
            ( cube_at yc1 p_05_14_0 )
            ( brick_at yb1 p_03_11_0 p_04_11_0 )
        )
    )       
    (:metric minimize (total-cost))
)