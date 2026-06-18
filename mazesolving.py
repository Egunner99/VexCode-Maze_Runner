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
    # ── MAIN DRIVE LOOP ──────────────────────────────────────────────────────
    # Drives forward while the wall is in range and no bumper collision has occurred
    while found_wall and not collision:
        print("entering main drive")
        drivetrain.drive(FORWARD)
        print(str(drivetrain.heading(DEGREES)))

        # If the robot has drifted more than 1° right or 5° left, correct course
        if (drivetrain.heading(DEGREES) > current_correct_heading + 1) or \
           (drivetrain.heading(DEGREES) < current_correct_heading - 5):
            drivetrain.turn_to_heading(current_correct_heading, DEGREES)

        # Wall is too far away — exit drive loop to re-acquire
        if distance_sensor.object_distance(INCHES) > inches_threshold:
            found_wall = False
            break

        # Bumper pressed — back up 3 inches and flag the collision
        if bumper_a.pressing():
            collision = True
            drivetrain.drive_for(REVERSE, 3, INCHES)

    # ── COLLISION HANDLER: Turn right 90° ────────────────────────────────────
    # Robot hit a wall head-on; rotate right to find a new path
    if collision and found_wall:
        print("entering main right loop")
        current_correct_heading += 90
        drivetrain.turn_to_heading(current_correct_heading, DEGREES)

        # Check if the wall is still in range after turning — if so, resume driving
        if distance_sensor.object_distance(INCHES) < inches_threshold:
            collision = False
            found_wall = True

        # Snap heading to the nearest cardinal direction (0, 90, 180, 270)
        if (current_correct_heading % 90) < 45:
            current_correct_heading -= (current_correct_heading % 90)
        else:
            current_correct_heading += (90 - (current_correct_heading % 90))

    # ── LOST WALL HANDLER: Turn left 90° and advance ─────────────────────────
    # Robot has driven past the wall; rotate left and move forward to re-acquire
    elif not collision and not found_wall:
        print("entering main left")
        current_correct_heading = (current_correct_heading - 90) % 360
        print(str(current_correct_heading))
        drivetrain.turn_to_heading(current_correct_heading, DEGREES)

        # Advance 15 inches to close the gap back to the wall
        drivetrain.drive_for(FORWARD, 15, INCHES)
        collision = False
        found_wall = True

        # Snap heading to the nearest cardinal direction
        if (current_correct_heading % 90) < 45:
            current_correct_heading -= (current_correct_heading % 90)
        else:
            current_correct_heading += (90 - (current_correct_heading % 90))
        current_correct_heading %= 360

    # ── SECONDARY RIGHT TURN ─────────────────────────────────────────────────
    # Fallback: neither actively colliding nor tracking a wall — rotate right to search
    else:
        print("secondary right")
        current_correct_heading += 90
        drivetrain.turn_to_heading(current_correct_heading, DEGREES)
        collision = False
        found_wall = True

        # Snap heading to the nearest cardinal direction
        if (current_correct_heading % 90) < 45:
            current_correct_heading -= (current_correct_heading % 90)
        else:
            current_correct_heading += (90 - (current_correct_heading % 90))
