(define (problem full) 
 (:domain lego_simple) 
 (:objects 
     operator
     - human
     left_arm
     right_arm
     - robot
     p_02_09_0
     p_06_13_0
     p_05_13_3
     p_02_10_4
     p_05_14_0
     p_05_13_2
     p_02_10_3
     p_05_12_2
     p_05_12_1
     p_02_11_3
     p_02_10_2
     p_02_11_2
     p_05_13_1
     p_05_14_1
     p_03_11_0
     p_04_11_0
     p_02_10_0
     p_02_11_0
     p_02_10_1
     p_02_11_1
     p_05_12_0
     p_05_13_0
     platform
     - pos
     rc1
     rc2
     rc3
     rc4
     - red_cube
     yc1
     - yellow_cube
     bc1
     bc2
     - blue_cube
     lc1
     lc2
     - light_cube
     oc1
     oc2
     - olive_cube
     yb1
     yb2
     yb3
     - yellow_brick
     bb1
     bb2
     - blue_brick
     rb1
     - red_brick
 )
 (:init 
     ( empty p_02_09_0 )
     ( under platform p_02_09_0 )
     ( empty p_06_13_0 )
     ( under platform p_06_13_0 )
     ( empty p_05_13_3 )
     ( under p_05_13_2 p_05_13_3 )
     ( empty p_02_10_4 )
     ( under p_02_10_3 p_02_10_4 )
     ( in_stock rc1 left_arm )
     ( in_stock rc2 operator )
     ( in_stock rc3 operator )
     ( in_stock rc4 operator )
     ( empty p_05_14_0 )
     ( under platform p_05_14_0 )
     ( in_stock yc1 operator )
     ( empty p_05_13_2 )
     ( under p_05_13_1 p_05_13_2 )
     ( empty p_02_10_3 )
     ( under p_02_10_2 p_02_10_3 )
     ( in_stock bc1 left_arm )
     ( in_stock bc2 operator )
     ( empty p_05_12_2 )
     ( under p_05_12_1 p_05_12_2 )
     ( in_stock lc1 operator )
     ( in_stock lc2 operator )
     ( empty p_05_12_1 )
     ( under p_05_12_0 p_05_12_1 )
     ( empty p_02_11_3 )
     ( under p_02_11_2 p_02_11_3 )
     ( in_stock oc1 left_arm )
     ( in_stock oc2 operator )
     ( empty p_02_10_2 )
     ( under p_02_10_1 p_02_10_2 )
     ( empty p_02_11_2 )
     ( under p_02_11_1 p_02_11_2 )
     ( empty p_05_13_1 )
     ( under p_05_13_0 p_05_13_1 )
     ( empty p_05_14_1 )
     ( under p_05_14_0 p_05_14_1 )
     ( empty p_03_11_0 )
     ( under platform p_03_11_0 )
     ( empty p_04_11_0 )
     ( under platform p_04_11_0 )
     ( in_stock yb1 left_arm )
     ( in_stock yb2 operator )
     ( in_stock yb3 operator )
     ( empty p_02_10_0 )
     ( under platform p_02_10_0 )
     ( empty p_02_11_0 )
     ( under platform p_02_11_0 )
     ( empty p_02_10_1 )
     ( under p_02_10_0 p_02_10_1 )
     ( empty p_02_11_1 )
     ( under p_02_11_0 p_02_11_1 )
     ( in_stock bb1 left_arm )
     ( in_stock bb2 operator )
     ( empty p_05_12_0 )
     ( under platform p_05_12_0 )
     ( empty p_05_13_0 )
     ( under platform p_05_13_0 )
     ( in_stock rb1 operator )
 )
 (:goal 
     (and
         (or
 
             (and
 
                 ( cube_at rc1 p_02_09_0 )
                 ( cube_at rc2 p_06_13_0 )
                 ( cube_at rc3 p_05_13_3 )
                 ( cube_at rc4 p_02_10_4 )
             )
             (and
 
                 ( cube_at rc1 p_02_09_0 )
                 ( cube_at rc2 p_06_13_0 )
                 ( cube_at rc3 p_02_10_4 )
                 ( cube_at rc4 p_05_13_3 )
             )
             (and
 
                 ( cube_at rc1 p_02_09_0 )
                 ( cube_at rc2 p_05_13_3 )
                 ( cube_at rc3 p_06_13_0 )
                 ( cube_at rc4 p_02_10_4 )
             )
             (and
 
                 ( cube_at rc1 p_02_09_0 )
                 ( cube_at rc2 p_05_13_3 )
                 ( cube_at rc3 p_02_10_4 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc1 p_02_09_0 )
                 ( cube_at rc2 p_02_10_4 )
                 ( cube_at rc3 p_06_13_0 )
                 ( cube_at rc4 p_05_13_3 )
             )
             (and
 
                 ( cube_at rc1 p_02_09_0 )
                 ( cube_at rc2 p_02_10_4 )
                 ( cube_at rc3 p_05_13_3 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc1 p_06_13_0 )
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_05_13_3 )
                 ( cube_at rc4 p_02_10_4 )
             )
             (and
 
                 ( cube_at rc1 p_06_13_0 )
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_02_10_4 )
                 ( cube_at rc4 p_05_13_3 )
             )
             (and
 
                 ( cube_at rc1 p_06_13_0 )
                 ( cube_at rc2 p_05_13_3 )
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_02_10_4 )
             )
             (and
 
                 ( cube_at rc1 p_06_13_0 )
                 ( cube_at rc2 p_05_13_3 )
                 ( cube_at rc3 p_02_10_4 )
                 ( cube_at rc4 p_02_09_0 )
             )
             (and
 
                 ( cube_at rc1 p_06_13_0 )
                 ( cube_at rc2 p_02_10_4 )
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_05_13_3 )
             )
             (and
 
                 ( cube_at rc1 p_06_13_0 )
                 ( cube_at rc2 p_02_10_4 )
                 ( cube_at rc3 p_05_13_3 )
                 ( cube_at rc4 p_02_09_0 )
             )
             (and
 
                 ( cube_at rc1 p_05_13_3 )
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_06_13_0 )
                 ( cube_at rc4 p_02_10_4 )
             )
             (and
 
                 ( cube_at rc1 p_05_13_3 )
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_02_10_4 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc1 p_05_13_3 )
                 ( cube_at rc2 p_06_13_0 )
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_02_10_4 )
             )
             (and
 
                 ( cube_at rc1 p_05_13_3 )
                 ( cube_at rc2 p_06_13_0 )
                 ( cube_at rc3 p_02_10_4 )
                 ( cube_at rc4 p_02_09_0 )
             )
             (and
 
                 ( cube_at rc1 p_05_13_3 )
                 ( cube_at rc2 p_02_10_4 )
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc1 p_05_13_3 )
                 ( cube_at rc2 p_02_10_4 )
                 ( cube_at rc3 p_06_13_0 )
                 ( cube_at rc4 p_02_09_0 )
             )
             (and
 
                 ( cube_at rc1 p_02_10_4 )
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_06_13_0 )
                 ( cube_at rc4 p_05_13_3 )
             )
             (and
 
                 ( cube_at rc1 p_02_10_4 )
                 ( cube_at rc2 p_02_09_0 )
                 ( cube_at rc3 p_05_13_3 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc1 p_02_10_4 )
                 ( cube_at rc2 p_06_13_0 )
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_05_13_3 )
             )
             (and
 
                 ( cube_at rc1 p_02_10_4 )
                 ( cube_at rc2 p_06_13_0 )
                 ( cube_at rc3 p_05_13_3 )
                 ( cube_at rc4 p_02_09_0 )
             )
             (and
 
                 ( cube_at rc1 p_02_10_4 )
                 ( cube_at rc2 p_05_13_3 )
                 ( cube_at rc3 p_02_09_0 )
                 ( cube_at rc4 p_06_13_0 )
             )
             (and
 
                 ( cube_at rc1 p_02_10_4 )
                 ( cube_at rc2 p_05_13_3 )
                 ( cube_at rc3 p_06_13_0 )
                 ( cube_at rc4 p_02_09_0 )
             )
     )
     ( cube_at yc1 p_05_14_0 )
         (or
 
             (and
 
                 ( cube_at bc1 p_05_13_2 )
                 ( cube_at bc2 p_02_10_3 )
             )
             (and
 
                 ( cube_at bc1 p_02_10_3 )
                 ( cube_at bc2 p_05_13_2 )
             )
     )
         (or
 
             (and
 
                 ( cube_at lc1 p_05_12_2 )
             )
     )
         (or
 
             (and
 
                 ( cube_at oc1 p_05_12_1 )
                 ( cube_at oc2 p_02_11_3 )
             )
             (and
 
                 ( cube_at oc1 p_02_11_3 )
                 ( cube_at oc2 p_05_12_1 )
             )
     )
         (or
 
             (and
 
                 ( brick_at yb1 p_02_10_2 p_02_11_2 )
                 ( brick_at yb2 p_05_13_1 p_05_14_1 )
                 ( brick_at yb3 p_03_11_0 p_04_11_0 )
             )
             (and
 
                 ( brick_at yb1 p_02_10_2 p_02_11_2 )
                 ( brick_at yb2 p_03_11_0 p_04_11_0 )
                 ( brick_at yb3 p_05_13_1 p_05_14_1 )
             )
             (and
 
                 ( brick_at yb1 p_05_13_1 p_05_14_1 )
                 ( brick_at yb2 p_02_10_2 p_02_11_2 )
                 ( brick_at yb3 p_03_11_0 p_04_11_0 )
             )
             (and
 
                 ( brick_at yb1 p_05_13_1 p_05_14_1 )
                 ( brick_at yb2 p_03_11_0 p_04_11_0 )
                 ( brick_at yb3 p_02_10_2 p_02_11_2 )
             )
             (and
 
                 ( brick_at yb1 p_03_11_0 p_04_11_0 )
                 ( brick_at yb2 p_02_10_2 p_02_11_2 )
                 ( brick_at yb3 p_05_13_1 p_05_14_1 )
             )
             (and
 
                 ( brick_at yb1 p_03_11_0 p_04_11_0 )
                 ( brick_at yb2 p_05_13_1 p_05_14_1 )
                 ( brick_at yb3 p_02_10_2 p_02_11_2 )
             )
     )
         (or
 
             (and
 
                 ( brick_at bb1 p_02_10_0 p_02_11_0 )
                 ( brick_at bb2 p_02_10_1 p_02_11_1 )
             )
             (and
 
                 ( brick_at bb1 p_02_10_1 p_02_11_1 )
                 ( brick_at bb2 p_02_10_0 p_02_11_0 )
             )
     )
     ( brick_at rb1 p_05_12_0 p_05_13_0 )
     )
 ) )