
from pydantic import BaseModel, ConfigDict, Field
from enum import Enum
import datetime

 # Full body
 # @TODO: how do we integrate these? same class as Isolated exercises? 
 #   CLEANS = Exercise(name="cleans", group=MuscleGroup.FULL_BODY)
 #   KETTLEBELL_SWINGS = Exercise(name="kettlebell", group=MuscleGroup.FULL_BODY)
 #   LANDMINES



class MuscleGroup(str, Enum):
    PUSH = "PUSH"
    PULL = "PULL"
    ABS = "ABS"
    LEGS = "LEGS"


class Exercise(BaseModel):
    model_config = ConfigDict(frozen=True)  # frozen makes it hashable, required for Enum values
    name: str
    group: MuscleGroup
    variation: str | None = None


class ExerciseEnum(Enum):
    '''
    These should all isolate a muscle groups as much as possible. 
    Their focus is pure strenght. No power exercises
    # @TODO: 
    # - include variations later. 
    # - Ideally they could be entries on a table. The table wont grow too much either and it could also keep PRs
    '''
    # Push
    CHEST_DUMBELL_PRESS = Exercise(name="chest_press", group=MuscleGroup.PUSH)
    INCLINE_CHEST_DUMBELL_PRESS = Exercise(name="incline_chest_press", group=MuscleGroup.PUSH)
    OVERHAND_DUMBELL_PRESS = Exercise(name="oh_press", group=MuscleGroup.PUSH)
    PUSHUPS = Exercise(name="pushups", group=MuscleGroup.PUSH)
    DUMBELL_LATERAL_RAISES = Exercise(name="dumbell_lateral_raises", group=MuscleGroup.PUSH)
    TRICEP_DOWN_EXTENSIONS = Exercise(name="tricep_down_extensions", group=MuscleGroup.PUSH)
    CABLE_FLYS = Exercise(name="cable_flys", group=MuscleGroup.PUSH)


    # Pull
    PULLUPS = Exercise(name="pull_ups", group=MuscleGroup.PULL)
    CHINUPS = Exercise(name="chin_ups", group=MuscleGroup.PULL)
    BICEP_CURLS = Exercise(name="bicep_curls", group=MuscleGroup.PULL)
    FACE_PULLS = Exercise(name="face_pulls", group=MuscleGroup.PULL)
    SEATED_ROWS = Exercise(name="seated_rows", group=MuscleGroup.PULL)

    # Abs
    PLANK = Exercise(name="plank", group=MuscleGroup.ABS)
    CAPTAINS_CHAIR_LEG_RAISES = Exercise(name="captains_chair_leg_raises", group=MuscleGroup.ABS)
    
    # Legs
    SQATS = Exercise(name="sqats", group=MuscleGroup.LEGS)
    LUNGES = Exercise(name="lunges", group=MuscleGroup.LEGS)
    BULGARIAN_SQUATS = Exercise(name="bulgarian_squats", group=MuscleGroup.LEGS)

    @property
    def exercise_name(self) -> str:
        return self.value.name

    @property
    def group(self) -> MuscleGroup:
        return self.value.group
    
    def __str__(self) -> str:
        return self.value.name

    # containers (lists, dicts, pydantic models) print members with repr, not str
    __repr__ = __str__


class ExerciseVolume(BaseModel):
    reps: int 
    sets: int = 3
    weight: int 

    def getTotal(self):
        return self.reps * self.sets * self.weight


## A basic workout is a set of exercises each with volume (reps, weight)
class Workout(BaseModel):
    date: datetime.date = Field(default_factory=datetime.date.today)
    mapping: dict[ExerciseEnum, ExerciseVolume]

    def list_exercises(self) -> list[ExerciseEnum]:
        return list(self.mapping.keys())

