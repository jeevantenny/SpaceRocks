"Contains useful stuff for debugging."
from functools import wraps
from time import perf_counter
from typing import Callable

DEBUG_MODE = False
PAUSE_ON_CRASH = False


class Cheats():
    """
    ## Cheats

    **invincible** - makes spaceship immune to asteroids and go through them  
    **no_obstacles** - prevents spawning of obstacles like asteroid or enemies  
    **no_point_combo** - player will gain no additional points from consecutive hits on asteroids  
    **show_bounding_boxes** - shows bounding boxes for entities  
    **instant_restart** - UNIMPLEMENTED  
    **no_lerp** - Turns of frame interpolation
    **ignore_colorkey** - turns of colorkey transparency, this also turns off background parallax
    
    **test_state** - loads a test state instead of regular game states
    **test_level"" - loads a level to test out when Play state is used

    **demo_mode:**  
    Loads the game in demo mode. The game will show a message indicating
    that it's in demo mode. No data will be read from or written to user_data
    folder the game always starts as if loaded up for the first time.

    **basic_engine:**  
    Uses the BasicEngine class to run the game instead of the main engine.
    """

    invincible = False
    no_obstacles = False
    no_point_combo = False
    show_bounding_boxes = False
    instant_restart = False
    no_lerp = False
    ignore_colorkey = False
    abundant_powerups = False

    test_state = None
    test_state_args = ()
    test_level = None

    demo_mode = False
    basic_engine = False
    game_speed = 1.0


def timeit(func: Callable):
    "Times how long it takes a function to run and prints this value to console."
    
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        output = func(*args, **kwargs)
        print(f"{func.__name__} took {perf_counter()-start:.4f}s")
        return output
    
    return wrapper


def disable_cheats():
    "Disables all cheats. Useful for testing."
    for attr in dir(Cheats):
        if not attr.startswith("__") and isinstance(getattr(Cheats, attr), bool):
            setattr(Cheats, attr, False)
    
    Cheats.test_state = None
    Cheats.test_state_args = ()
    Cheats.test_level = None
    Cheats.game_speed = 1.0
