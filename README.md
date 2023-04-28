# decision_making_pacbot

Decision Making Repo

## Getting started

1. Run Ros Master
```sh
$ roscore
```

2. Launch Planning Server
```sh
$ . devel/setup.bash
$ roslaunch ros_planning ros_planning.launch help:=True pattern:=complex
```
_** help can be True or False -case sensitive- True means the red blocks will be executed first, False is a normal planner execution.
** pattern can be simple or complex_



