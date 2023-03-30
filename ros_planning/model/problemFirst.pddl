(define (problem complex) 
 (:domain lego) 
 (:objects 
     operator
     - human
     robot_arm
     - robot
     p_02_08_0
     p_05_11_0
     p_02_09_0
     p_06_13_0
     p_05_14_0
     p_03_11_0
     p_04_11_0
     p_02_10_0
     p_02_11_0
     p_05_12_0
     p_05_13_0
     platform
     - pos
     wc3
     wc4
     wc5
     - white_cube
     rc2
     rc3
     rc4
     rc5
     - red_cube
     yc1
     - yellow_cube
     bc2
     - blue_cube
     lc1
     lc2
     - light_cube
     oc2
     oc3
     - olive_cube
     yb2
     yb3
     yb4
     - yellow_brick
     bb2
     bb3
     - blue_brick
     rb1
     - red_brick
 )
 (:init 
     ( under platform p_02_08_0 )
     ( empty p_05_11_0 )
     ( under platform p_05_11_0 )
     ( in_stock wc3 operator )
     ( in_stock wc4 operator )
     ( in_stock wc5 operator )
     ( empty p_02_09_0 )
     ( under platform p_02_09_0 )
     ( empty p_06_13_0 )
     ( under platform p_06_13_0 )
     ( in_stock rc2 robot_arm )
     ( in_stock rc3 operator )
     ( in_stock rc4 operator )
     ( in_stock rc5 operator )
     ( empty p_05_14_0 )
     ( under platform p_05_14_0 )
     ( in_stock yc1 operator )
     ( in_stock bc2 robot_arm )
     ( in_stock lc1 operator )
     ( in_stock lc2 operator )
     ( in_stock oc2 robot_arm )
     ( in_stock oc3 operator )
     ( empty p_03_11_0 )
     ( under platform p_03_11_0 )
     ( empty p_04_11_0 )
     ( under platform p_04_11_0 )
     ( in_stock yb2 robot_arm )
     ( in_stock yb3 operator )
     ( in_stock yb4 operator )
     ( empty p_02_10_0 )
     ( under platform p_02_10_0 )
     ( empty p_02_11_0 )
     ( under platform p_02_11_0 )
     ( in_stock bb2 robot_arm )
     ( in_stock bb3 operator )
     ( empty p_05_12_0 )
     ( under platform p_05_12_0 )
     ( empty p_05_13_0 )
     ( under platform p_05_13_0 )
     ( in_stock rb1 operator )
 )
 (:goal
 (and 
         (or
 
                     ( cube_at wc4 p_05_11_0 )
                     ( cube_at wc5 p_05_11_0 )
                     ( cube_at wc3 p_05_11_0 )
     )
         (or
 
             (and
 
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc5 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc2 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc5 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc4 p_02_09_0 )
                 ( cube_at rc2 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc4 p_02_09_0 )
                 ( cube_at rc3 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc4 p_02_09_0 )
                 ( cube_at rc5 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc5 p_02_09_0 )
                 ( cube_at rc2 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc5 p_02_09_0 )
                 ( cube_at rc3 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc5 p_02_09_0 )
                 ( cube_at rc4 p_06_13_0 )
             )
     )
     ( cube_at yc1 p_05_14_0 )
         (or
 
                     ( brick_at yb2 p_03_11_0 p_04_11_0 )
                     ( brick_at yb3 p_03_11_0 p_04_11_0 )
                     ( brick_at yb4 p_03_11_0 p_04_11_0 )
     )
         (or
 
                     ( brick_at bb2 p_02_10_0 p_02_11_0 )
                     ( brick_at bb3 p_02_10_0 p_02_11_0 )
     )
     ( brick_at rb1 p_05_12_0 p_05_13_0 )
 )
) )