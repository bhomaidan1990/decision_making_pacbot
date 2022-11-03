# decision_making_pacbot

Decision Making Repo

## Getting started

1. Optional: Run Ros Master
```sh
$ roscore
```

2. Launch Planning Server
```sh
$ . devel/setup.bash
$ roslaunch ros_planning ros_planning.launch
```

3. Test Planning with test Publisher:
```sh
$ rosrun test_pub pub.py
```
> note: you can change line `35` of `pub.py` to chose paterrn `"simple"` or `"complex"`
