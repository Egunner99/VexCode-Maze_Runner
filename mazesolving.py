brain.timer.time(SECONDS)


found_wall = True
collision = False


drivetrain.set_stopping(COAST)
drivetrain.set_heading(0, DEGREES)
drivetrain.set_drive_velocity(40, PERCENT)
drivetrain.set_turn_velocity(70, PERCENT)


optical_sensor.set_light(LedStateType.ON)


current_correct_heading = drivetrain.heading(DEGREES)
inches_threshold = 10  # ideal threshold




while True:
    # MAIN DRIVE LOOP
    while found_wall and not collision:
        print("entering main drive")
        drivetrain.drive(FORWARD)


        print(str(drivetrain.heading(DEGREES)))


        # Heading correction
        if (drivetrain.heading(DEGREES) > current_correct_heading + 1) or \
           (drivetrain.heading(DEGREES) < current_correct_heading - 5):
            drivetrain.turn_to_heading(current_correct_heading, DEGREES)


        # Lost the wall
        if distance_sensor.object_distance(INCHES) > inches_threshold:
            found_wall = False
            break


        # Collision detected
        if bumper_a.pressing():
            collision = True
            drivetrain.drive_for(REVERSE, 3, INCHES)
    # COLLISION → TURN RIGHT
    if collision and found_wall:
        print("entering main right loop")


        current_correct_heading += 90
        drivetrain.turn_to_heading(current_correct_heading, DEGREES)


        if distance_sensor.object_distance(INCHES) < inches_threshold:
            collision = False
            found_wall = True


        # Snap heading to nearest 90°
        if (current_correct_heading % 90) < 45:
            current_correct_heading -= (current_correct_heading % 90)
        else:
            current_correct_heading += (90 - (current_correct_heading % 90))
    # LOST WALL → TURN LEFT
    elif not collision and not found_wall:
        print("entering main left")


        current_correct_heading = (current_correct_heading - 90) % 360
        print(str(current_correct_heading))


        drivetrain.turn_to_heading(current_correct_heading, DEGREES)
        drivetrain.drive_for(FORWARD, 15, INCHES)


        collision = False
        found_wall = True


        # Snap heading to nearest 90°
        if (current_correct_heading % 90) < 45:
            current_correct_heading -= (current_correct_heading % 90)
        else:
            current_correct_heading += (90 - (current_correct_heading % 90))


        current_correct_heading %= 360






    # SECONDARY RIGHT TURN
    else:
        print("secondary right")


        current_correct_heading += 90
        drivetrain.turn_to_heading(current_correct_heading, DEGREES)


        collision = False
        found_wall = True


        # Snap heading to nearest 90°
        if (current_correct_heading % 90) < 45:
            current_correct_heading -= (current_correct_heading % 90)
        else:
            current_correct_heading += (90 - (current_correct_heading % 90))
