# Lesson 29: Vectors and arrays in NumPy: broadcasting, dot product and norms

From the **Data Careers with Python** on [learningquiz.in](https://learningquiz.in). Used in the video **Session 4, Machine Learning**.

## How to run

First time? Follow the setup in the [main README](../../../../README.md#how-to-run-the-examples). Then, from the top folder of the repo:

```bash
cd tutorials/data-careers/part5-maths/29-vectors
python ex1.py
python ex1_try_cosine_against_the_angle.py
python ex1_try_centre_the_rows_the_wrong_way.py
```

Each `ex` file is the lesson's example; each `_try_` file is one of its "try this change" versions. Files marked *stops with an error on purpose* end with an error message: that is what they teach.

## What you should see

### `ex1.py`: Original

```
[ 4. 10. 18.]
32.0
5.0
0.9746
[[-15. -15. -15.]
 [ 15.  15.  15.]]
(3, 4)
```

### `ex1_try_cosine_against_the_angle.py`: Cosine against the angle

```
[ 4. 10. 18.]
32.0
5.0
0.9746
[[-15. -15. -15.]
 [ 15.  15.  15.]]
(3, 4)
```

### `ex1_try_centre_the_rows_the_wrong_way.py`: Centre the rows the wrong way (stops with an error on purpose)

```
[ 4. 10. 18.]
32.0
5.0
0.9746
Traceback (most recent call last):
  File "ex1_try_centre_the_rows_the_wrong_way.py", line 19, in <module>
    print(X - X.mean(axis=1))
          ~~^~~~~~~~~~~~~~~~
ValueError: operands could not be broadcast together with shapes (2,3) (2,)
```
