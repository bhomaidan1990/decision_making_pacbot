(define (problem complex) 
 (:domain lego) 
 (:objects 
     operator
     - human
     robot_arm
     - robot
     p_05_13_3
     p_02_11_3
     p_02_10_3
     p_02_09_2
     p_05_13_2
     p_05_12_2
     p_02_10_2
     p_02_11_2
     platform
     - pos
     wc2
     wc3
     wc4
     - white_cube
       rc8
       rc5
     rc6
     rc7
   
     - red_cube
     yc1
     - yellow_cube
     bc2
     bc3
     bc4
     - blue_cube
     yb2
     yb3
     - yellow_brick
     bb2
     - blue_brick
     rb2
     - red_brick
 )
 (:init 
 (= (total-cost) 0) 
     ( in_stock wc2 operator )
     ( in_stock wc3 operator )
     ( in_stock wc4 operator )
     ( empty p_05_13_3 )
     ( under p_05_13_2 p_05_13_3 )
     ( under p_02_11_2 p_02_11_3 )
     ( in_stock rc8 robot_arm )
     ( in_stock rc5 operator )
     ( in_stock rc6 operator )
     ( in_stock rc7 operator )
     
     ( in_stock yc1 operator )
     ( empty p_02_10_3 )
     ( under p_02_10_2 p_02_10_3 )
     ( in_stock bc2 operator )
     ( in_stock bc3 operator )
     ( in_stock bc4 operator )
     ( in_stock yb2 operator )
     ( in_stock yb3 operator )
     ( in_stock bb2 operator )
     ( in_stock rb2 operator )
 )
 (:goal
 (and 
         (or
 
                     ( cube_at rc8 p_05_13_3 )
                     ( cube_at rc5 p_05_13_3 )
                     ( cube_at rc6 p_05_13_3 )
                     ( cube_at rc7 p_05_13_3 )
                     
     )
         (or
 
                     ( cube_at bc2 p_02_10_3 )
                     ( cube_at bc3 p_02_10_3 )
                     ( cube_at bc4 p_02_10_3 )
     )
 )
) (:metric minimize (total-cost)) 
)