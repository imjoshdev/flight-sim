import math

def main() -> None:
    print("Hello from flight-sim!")

class Trajectory:
    range: int
    maximum_height: int
    flight_time: int

    def __init__(self, range, maximum_height, flight_time):
        self.range = range;
        self.maximum_height = maximum_height;
        self.flight_time = flight_time;

class Vehicle:
    mass: int
    drag_coefficient: int
    frontal_area: int

    def __init__(self, mass, drag_coefficient, frontal_area):
        self.mass = mass;
        self.drag_coefficient = drag_coefficient
        self.frontal_area = frontal_area

def gravity(launch_speed: int, launch_angle: int, gravity: int) -> Trajectory:
    range = ((launch_speed ** 2) * math.sin(math.radians((2 * launch_angle)))) / gravity
    maximum_height = ((launch_speed ** 2) * (math.sin(math.radians(launch_angle)) ** 2)) / (2 * gravity);
    flight_time = ((2*launch_speed) * math.sin(math.radians(launch_angle))) / gravity;
    print("range ", range);
    print("maximum_height ", maximum_height);
    print("flight_time ", flight_time);

    return Trajectory(range, maximum_height, flight_time);

def speed(vx: int, vy: int) -> int:
    return math.sqrt(vx**2 + vy**2)

def air_density(altitude: int) -> int:
    sea_level_density = 1.225 # 1.225 kg/m³
    scale_height = 8500 # sea_level_density
    air_density = sea_level_density * (math.e) ** (-altitude / scale_height)

    return air_density;

def drag_force(vx: int, vy: int, altitude: int, vehicle: Vehicle) -> tuple[int, int]:
    vehSpeed = speed(vx, vy)
    air_density = air_density(altitude);
    f_drag = (1 / 2) * air_density * (vehSpeed ** 2) * vehicle.drag_coefficient * vehicle.frontal_area;
    fx = -f_drag * (vx / speed);
    fy = -f_drag * (vy / speed);
    return fx, fy;

def gravity_force(mass: int) -> tuple[int, int]:
    return 0, -(mass * 9.81)

class SimInfo:
    time_since_launch: int
    horizontal_distance: int
    height_above_ground: int
    horizontal_velocity: int
    vertical_velocity: int

    def __init__(self, time_since_launch: int, horizontal_distance: int, height_above_ground: int, horizontal_velocity: int, vertical_velocity: int):
        self.time_since_launch = time_since_launch
        self.horizontal_distance = horizontal_distance
        self.height_above_ground = height_above_ground
        self.horizontal_velocity = horizontal_velocity
        self.vertical_velocity = vertical_velocity

def simulate(launch_speed: int, launch_angle_degrees: int, time_step_dt: int, vehicle: Vehicle):
    sims = [];
    sim = SimInfo(0, 0, 0, launch_speed * math.cos(math.radians(launch_angle_degrees)), launch_speed * math.sin(math.radians(launch_angle_degrees)));
    sims.append(sims);

    while sim.height_above_ground > 0:
        gravityX, gravityY = gravity_force(vehicle.mass)
        dragX, dragY = drag_force(sim.horizontal_velocity, sim.vertical_velocity, sim.height_above_ground, vehicle)
        totalX = gravityX + dragX;
        totalY = gravityY + dragY;
        ax = totalX / vehicle.mass;
        ay = totalY / vehicle.mass;
        sim.horizontal_distance = sim.horizontal_distance + sim.horizontal_velocity * time_step_dt
        sim.height_above_ground = sim.height_above_ground + sim.vertical_velocity * time_step_dt
        sim.horizontal_velocity = sim.horizontal_velocity + ax * time_step_dt
        sim.vertical_velocity = sim.vertical_velocity + ay * time_step_dt
        sim.time_since_launch + sim.time_since_launch + time_step_dt

    
