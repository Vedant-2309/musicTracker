# {{PROBLEM}} Class Design Recipe

## 1. Describe the Problem

As a user
So that I can keep track of my music listening
I want to add tracks I've listened to and see a list of them.


## 2. Design the Class Interface

_Include the initializer, public properties, and public methods with all parameters, return values, and side-effects._

```python
# EXAMPLE

class MusicTracker:

    def __init__(self):
        # Parameters:
        # self
        # Side effects:
        # creating an empty list

    def add_track(self, track_name):
        # Parameters:
        #   track_name: string representing tracks added
        # Returns:
        #   Nothing
        # Side-effects
        #   adds track_name to empty list track

    def list_tracks(self):
        # Returns:
        #   A list of tracks added
```

## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

"""
Given no input
checks that the list is empty when no tracks are added
"""
tracker = MusicTracker()
# Returns nothing

"""
Given single track is added
adds track to the list
"""
tracker = MusicTracker()
tracker.add_track("Be quiet and drive (Far Away)")
# adds the track to the empty list

"""
Given multiple tracks are added
adds all tracks to the list
"""
tracker = MusicTracker()
tracker.add_track("Be quiet and drive (Far Away)")
tracker.add_track("My own summer (Shove It)")
tracker.add_track("Rosemary")

```

_Encode each example as a test. You can add to the above list as you go._

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
