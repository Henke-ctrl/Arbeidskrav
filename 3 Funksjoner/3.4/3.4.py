def test_funksjon(func, args, expected_result):
  
    try:
        actual_result = func(*args)
        return actual_result == expected_result
        
    except Exception:
        return False

def add(a, b):
    return a + b

def multiply(x, y):
    return x * y

if __name__ == "__main__":
    print("Test av funksjoner")
    print("="*20)
    
    result1 = test_funksjon(add, (2, 3), 5)
    print(f"Test add(2, 3) = 5: {'PASS' if result1 else 'FAIL'}")
    
    result2 = test_funksjon(add, (10, 5), 15)
    print(f"Test add(10, 5) = 15: {'PASS' if result2 else 'FAIL'}")
    
    result3 = test_funksjon(multiply, (4, 5), 20)
    print(f"Test multiply(4, 5) = 20: {'PASS' if result3 else 'FAIL'}")
    
    result4 = test_funksjon(multiply, (3, 7), 21)
    print(f"Test multiply(3, 7) = 21: {'PASS' if result4 else 'FAIL'}")

    result5 = test_funksjon(add, (2, 2), 5)
    print(f"Test add(2, 2) = 5: {'PASS' if result5 else 'FAIL'} (skal være feil)")
    
    # Def add (a, b):
    # return a + b
    # def test_function(func, args, expected):
    # actual?func(*args)
    # return actual == expected
    #Test_function(func:add, args: (2,3), expected: 5)
    #