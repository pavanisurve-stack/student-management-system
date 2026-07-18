from student import *


def setup_function():
    students.clear()


def test1():
    add_student(1,"Rahul")
    assert students[1]=="Rahul"


def test2():
    add_student(2,"Riya")
    assert search_student(2)=="Riya"


def test3():
    add_student(3,"ABC")
    remove_student(3)
    assert search_student(3)==None


def test4():
    add_student(4,"XYZ")
    update_student(4,"PQR")
    assert search_student(4)=="PQR"


def test5():
    assert search_student(50)==None


def test6():
    remove_student(10)
    assert True


def test7():
    update_student(5,"Hello")
    assert search_student(5)==None


def test8():
    add_student(1,"A")
    add_student(2,"B")
    assert len(students)==2


def test9():
    assert isinstance(students,dict)


def test10():
    add_student(10,"Pavani")
    assert search_student(10)=="Pavani"