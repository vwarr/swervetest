import pygame
import math

pygame.init()

WIDTH, HEIGHT = 1200, 800
BACKGROUND_COLOR = (30, 30, 30)
ROBOT_COLOR = (100, 150, 200)
WHEEL_COLOR = (200, 200, 50)
VELOCITY_COLOR = (255, 100, 100)
TEXT_COLOR = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Swerve Drive Visualization")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 24)

class SwerveModule:
    def __init__(self, x, y, name):
        self.x = x  # Position relative to robot center
        self.y = y
        self.name = name
        self.angle = 0  # Wheel orientation angle (radians)
        self.speed = 0  # Wheel speed
        self.width = 30
        self.height = 10

    def calculate_kinematics(self, vx, vy, omega, robot_x, robot_y):
        # Calculate wheel velocity components
        # vx, vy: desired robot velocity in x, y
        # omega: desired robot angular velocity

        # Velocity due to translation
        wheel_vx = vx
        wheel_vy = vy

        # Velocity due to rotation around robot center
        wheel_vx += -omega * self.y
        wheel_vy += omega * self.x

        # Calculate wheel angle and speed
        self.speed = math.sqrt(wheel_vx**2 + wheel_vy**2)
        if self.speed > 0:
            self.angle = math.atan2(wheel_vy, wheel_vx)

    def draw(self, screen, robot_x, robot_y, robot_angle):
        # Calculate wheel position in world coordinates
        cos_robot = math.cos(robot_angle)
        sin_robot = math.sin(robot_angle)

        world_x = robot_x + self.x * cos_robot - self.y * sin_robot
        world_y = robot_y + self.x * sin_robot + self.y * cos_robot

        # Draw wheel rectangle
        wheel_angle = self.angle + robot_angle

        # Calculate wheel corner points
        cos_wheel = math.cos(wheel_angle)
        sin_wheel = math.sin(wheel_angle)

        half_width = self.width / 2
        half_height = self.height / 2

        corners = [
            (-half_width, -half_height),
            (half_width, -half_height),
            (half_width, half_height),
            (-half_width, half_height)
        ]

        rotated_corners = []
        for cx, cy in corners:
            rx = cx * cos_wheel - cy * sin_wheel + world_x
            ry = cx * sin_wheel + cy * cos_wheel + world_y
            rotated_corners.append((rx, ry))

        pygame.draw.polygon(screen, WHEEL_COLOR, rotated_corners)

        # Draw velocity vector
        if self.speed > 0:
            vector_length = min(self.speed * 20, 50)  # Scale for visualization
            end_x = world_x + vector_length * cos_wheel
            end_y = world_y + vector_length * sin_wheel
            pygame.draw.line(screen, VELOCITY_COLOR, (world_x, world_y), (end_x, end_y), 3)

        # Draw module label
        text = font.render(self.name, True, TEXT_COLOR)
        text_rect = text.get_rect(center=(world_x, world_y - 25))
        screen.blit(text, text_rect)

class SwerveRobot:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = 0  # Robot orientation
        self.width = 120
        self.height = 80

        # Create four swerve modules (positions relative to robot center)
        module_x = self.width / 2 - 20
        module_y = self.height / 2 - 20

        self.modules = [
            SwerveModule(module_x, module_y, "FL"),    # Front Left
            SwerveModule(-module_x, module_y, "FR"),   # Front Right
            SwerveModule(-module_x, -module_y, "BL"),  # Back Left
            SwerveModule(module_x, -module_y, "BR")    # Back Right
        ]

        # Control inputs
        self.desired_vx = 0
        self.desired_vy = 0
        self.desired_omega = 0

    def update_kinematics(self):
        for module in self.modules:
            module.calculate_kinematics(
                self.desired_vx,
                self.desired_vy,
                self.desired_omega,
                self.x,
                self.y
            )

    def update_position(self, dt):
        # Update robot position based on current velocities
        cos_angle = math.cos(self.angle)
        sin_angle = math.sin(self.angle)

        # Convert body-relative velocities to world velocities
        world_vx = self.desired_vx * cos_angle - self.desired_vy * sin_angle
        world_vy = self.desired_vx * sin_angle + self.desired_vy * cos_angle

        self.x += world_vx * dt
        self.y += world_vy * dt
        self.angle += self.desired_omega * dt

        # Keep robot on screen
        self.x = max(self.width/2, min(WIDTH - self.width/2, self.x))
        self.y = max(self.height/2, min(HEIGHT - self.height/2, self.y))

    def draw(self, screen):
        # Draw robot chassis
        cos_angle = math.cos(self.angle)
        sin_angle = math.sin(self.angle)

        half_width = self.width / 2
        half_height = self.height / 2

        corners = [
            (-half_width, -half_height),
            (half_width, -half_height),
            (half_width, half_height),
            (-half_width, half_height)
        ]

        rotated_corners = []
        for cx, cy in corners:
            rx = cx * cos_angle - cy * sin_angle + self.x
            ry = cx * sin_angle + cy * cos_angle + self.y
            rotated_corners.append((rx, ry))

        pygame.draw.polygon(screen, ROBOT_COLOR, rotated_corners, 3)

        # Draw robot center point
        pygame.draw.circle(screen, (255, 255, 255), (int(self.x), int(self.y)), 3)

        # Draw robot heading indicator
        indicator_length = 40
        end_x = self.x + indicator_length * cos_angle
        end_y = self.y + indicator_length * sin_angle
        pygame.draw.line(screen, (255, 255, 255), (self.x, self.y), (end_x, end_y), 2)

        # Draw all modules
        for module in self.modules:
            module.draw(screen, self.x, self.y, self.angle)

def draw_instructions(screen):
    instructions = [
        "Swerve Drive Visualization",
        "",
        "Controls:",
        "WASD - Translate robot",
        "Q/E - Rotate robot",
        "R - Reset position",
        "",
        "Yellow rectangles = wheels",
        "Red lines = wheel velocity vectors",
        "Blue outline = robot chassis"
    ]

    y_offset = 10
    for instruction in instructions:
        text = font.render(instruction, True, TEXT_COLOR)
        screen.blit(text, (10, y_offset))
        y_offset += 25

def draw_telemetry(screen, robot):
    telemetry = [
        f"Robot Position: ({robot.x:.1f}, {robot.y:.1f})",
        f"Robot Angle: {math.degrees(robot.angle):.1f}°",
        f"Desired Vx: {robot.desired_vx:.2f}",
        f"Desired Vy: {robot.desired_vy:.2f}",
        f"Desired Omega: {math.degrees(robot.desired_omega):.1f}°/s",
        "",
        "Module Angles:",
    ]

    for module in robot.modules:
        telemetry.append(f"{module.name}: {math.degrees(module.angle):.1f}°, Speed: {module.speed:.2f}")

    y_offset = 10
    for line in telemetry:
        text = font.render(line, True, TEXT_COLOR)
        text_rect = text.get_rect()
        text_rect.topright = (WIDTH - 10, y_offset)
        screen.blit(text, text_rect)
        y_offset += 22

def main():
    robot = SwerveRobot(WIDTH // 2, HEIGHT // 2)
    running = True

    # Control parameters
    translation_speed = 300  # pixels per second
    rotation_speed = 2.0     # radians per second

    while running:
        dt = clock.tick(60) / 1000.0  # Delta time in seconds

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Handle continuous key presses
        keys = pygame.key.get_pressed()

        # Reset velocities
        robot.desired_vx = 0
        robot.desired_vy = 0
        robot.desired_omega = 0

        # Translation controls (WASD)
        if keys[pygame.K_w]:
            robot.desired_vy = -translation_speed  # Up (negative Y)
        if keys[pygame.K_s]:
            robot.desired_vy = translation_speed   # Down (positive Y)
        if keys[pygame.K_a]:
            robot.desired_vx = -translation_speed  # Left (negative X)
        if keys[pygame.K_d]:
            robot.desired_vx = translation_speed   # Right (positive X)

        # Rotation controls (Q/E)
        if keys[pygame.K_q]:
            robot.desired_omega = -rotation_speed  # Counter-clockwise
        if keys[pygame.K_e]:
            robot.desired_omega = rotation_speed   # Clockwise

        # Reset position (R)
        if keys[pygame.K_r]:
            robot.x = WIDTH // 2
            robot.y = HEIGHT // 2
            robot.angle = 0

        # Update robot
        robot.update_kinematics()
        robot.update_position(dt)

        # Draw everything
        screen.fill(BACKGROUND_COLOR)
        robot.draw(screen)
        draw_instructions(screen)
        draw_telemetry(screen, robot)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()