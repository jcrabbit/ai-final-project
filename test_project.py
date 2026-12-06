$ pytest -v
============================= test session starts ==============================
platform linux -- Python 3.11.8, pytest-8.0.0, pluggy-1.4.0
rootdir: /path/to/ai-final-project
collected 7 items

test_project.py::test_정상_행은_남는다 PASSED                              [ 14%]
test_project.py::test_빈_칸은_버린다 PASSED                                [ 28%]
test_project.py::test_경계값_최댓값_유효[0-True] PASSED                  [ 42%]
test_project.py::test_경계값_최댓값_유효[1-True] PASSED                  [ 57%]
test_project.py::test_경계값_최댓값_유효[29-True] PASSED                 [ 71%]
test_project.py::test_경계값_최댓값_유효[30-True] PASSED                 [ 85%]
test_project.py::test_경계값_최댓값_유효[31-False] PASSED                [100%]

============================== 7 passed in 0.04s ===============================
