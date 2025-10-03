# Swerve Drive Test Visualizer

This project provides a pygame-based visualizer for testing swerve drive wheel calculations. The visualizer allows you to input twist messages and see how the four wheels respond in real-time.

## Features

- **Real-time Visualization**: Four colored rectangles representing each wheel (Front Left, Front Right, Rear Left, Rear Right)
- **Interactive Controls**: Keyboard input to control linear and angular velocities
- **Visual Feedback**: Arrows showing wheel velocities and directions
- **Live Data Display**: Real-time display of calculated wheel velocities and angles

## Installation

1. Make sure you have Python 3 installed
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install pygame:
   ```bash
   pip install pygame
   ```

## Usage

Run the visualizer:
```bash
python3 pygame_test.py
```

### Controls

- **W/S**: Control Linear X (Forward/Backward movement)
- **A/D**: Control Linear Y (Left/Right movement)  
- **Q/E**: Control Angular Z (Rotation)
- **R**: Reset Linear X to 0
- **T**: Reset Linear Y to 0
- **Y**: Reset Angular Z to 0
- **SPACE**: Reset all values to 0
- **ESC**: Quit the application

### Understanding the Display

- **Gray Rectangle**: Robot chassis
- **Colored Rectangles**: Individual wheels
  - Red: Front Left (FL)
  - Green: Front Right (FR)
  - Blue: Rear Left (RL)
  - Yellow: Rear Right (RR)
- **Black Arrows**: Show wheel velocity and direction
- **Info Panel**: Displays current twist values and calculated wheel data

## How It Works

The visualizer uses the `swerve_math` function from `swervemath.py` to calculate:
- Wheel velocities (how fast each wheel should spin)
- Wheel angles (what direction each wheel should point)

These calculations are based on the input twist message (linear and angular velocities) and the robot's physical parameters.

## Files

- `pygame_test.py`: Main visualizer application
- `swervemath.py`: Contains the swerve drive mathematics
- `test.py`: Simple test script (original)
