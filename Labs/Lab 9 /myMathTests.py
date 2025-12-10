# Jackson McCarty           11/05/25
# This code fixes a math file and makes the equations correct

import pytest
import myMath
from myMath import add
def test_add():
    assert add(1,2)==3
    assert add(-2,-1)==-3
    assert add (0,0)==0
    assert add(3,8)==11
from myMath import subtract 
def test_subtract():
    assert subtract(2,1)==1
    assert subtract(10,1)==9
    assert subtract(-5,2)==-7
from myMath import multiply
def test_multiply():
    assert multiply(2,3)==6
    assert multiply(2,7)==14
    assert multiply(3,12)==36
    assert multiply(-3,4)==-12
from myMath import divide
def test_divide():
    assert divide(-2,-1)==2
    assert divide(3,1)==3
    assert divide(12,6)==2
    assert divide(7,2)==3.5
    with pytest.raises(ZeroDivisionError):
        divide(3,0) 
    # assert divide(3,0)==0
from myMath import power
def test_power():
    assert power(1,2)==1
    assert power(2,-2)==0.25
    assert power(-3,4)==81
    assert power(-4,-1)==-0.25
    assert power(-2,3)==-8
from myMath import factorial
def test_factorial():
    assert factorial(5)==120
    assert factorial(1)==1
    assert factorial(0)==1
from myMath import is_prime
def test_is_prime():
    assert is_prime(8)==False
    assert is_prime(1)==False
    assert is_prime(2)==True
    assert is_prime(-3)==False
from myMath import sum_of_digits
def test_sum_of_digits():
    assert sum_of_digits(123)==6
    assert sum_of_digits(576)==18
    assert sum_of_digits(7)==7
from myMath import gcd
def test_gcd():
    assert gcd(10,5)==5
    assert gcd(7,2)==1
    assert gcd(-100,10)==10
from myMath import fib
# def test_fib():
#     assert fib()
from myMath import lcm
def test_lcm():
    assert lcm(2,6)==6
    assert lcm(12,14)==2
    



    
