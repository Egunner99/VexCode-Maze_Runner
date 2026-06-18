# VEX Wall Follower
Developed by Giovanni Mayorga, Andrew Berman, Nino Kramer

Autonomous wall-following robot built in VEXcode. Drives forward along a wall, corrects heading drift, and handles collisions or a lost wall by turning and re-acquiring.

---

## Hardware

- Drivetrain
- Distance sensor (wall proximity)
- Bumper: `bumper_a` (collision detection)
- Optical sensor (kept on throughout)

---

## Behavior

**Driving:** moves forward while the wall is within `inches_threshold` (default 10 in). Auto-corrects if heading drifts more than 1° right or 5° left.

**Collision** (`bumper_a` pressed): backs up 3 inches, turns right 90°, snaps to nearest cardinal heading.

**Wall lost** (distance > threshold): turns left 90°, advances 15 inches to re-acquire, snaps heading.

**Fallback:** if state is ambiguous, turns right 90° and resets.

---

## Tuning

```python
inches_threshold = 10                        # wall detection range
drivetrain.set_drive_velocity(40, PERCENT)   # forward speed
drivetrain.set_turn_velocity(70, PERCENT)    # turn speed
```

Heading correction sensitivity is set here:
```python
if heading > current_correct_heading + 1 or heading < current_correct_heading - 5:
```

---

## Setup

1. Configure all devices in VEXcode to match the names in the code
2. Place the robot with the wall on its **left side**
3. Orient it in the direction you want it to start. The heading is read at startup
4. Download and run
