from utils.position import Position


r, c, x = 3, 4, 7  # Doesn't matter, just an arbitrary number


def test_int_arithmetic():
    t = Position(r, c)
    
    assert t + x   == Position(r + x, c + x)
    assert t - x   == Position(r - x, c - x)
    assert t * x   == Position(r * x, c * x)
    assert t // x  == Position(r // x, c // x)
    assert t % x   == Position(r % x, c % x)
    
    assert x + t   == Position(x + r, x + c)
    assert x - t   == Position(x - r, x - c)
    assert x * t   == Position(x * r, x * c)
    
    t += x
    assert t == Position(r + x, c + x)
    t = Position(r, c)

    t -= x
    assert t == Position(r - x, c - x)
    t = Position(r, c)
    
    t *= x
    assert t == Position(r * x, c * x)
    t = Position(r, c)
    

def test_pos_arithmetic():
    r1, c1 = r, c
    r2, c2 = r1+1, c1+1
    t1 = Position(r1, c1)
    t2 = Position(r2, c2)
    
    assert t1 + t2   == Position(r1 + r2, c1 + c2)
    assert t1 - t2   == Position(r1 - r2, c1 - c2)
    assert t1 * t2   == Position(r1 * r2, c1 * c2)
    assert t1 // t2  == Position(r1 // r2, c1 // c2)
    
    assert t2 + t1   == Position(r2 + r1, c2 + c1)
    assert t2 - t1   == Position(r2 - r1, c2 - c1)
    assert t2 * t1   == Position(r2 * r1, c2 * c1)
    
    t1 += t2
    assert t1 == Position(r1 + r2, c1 + c2)
    t1 = Position(r1, c1)

    t1 -= t2
    assert t1 == Position(r1 - r2, c1 - c2)
    t1 = Position(r1, c1)
    
    t1 *= t2
    assert t1 == Position(r1 * r2, c1 * c2)
    t1 = Position(r1, c1)


def test_functions():
    t = Position(r, c)
    
    assert min(t)  == min(r, c)
    assert max(t)  == max(r, c)
    assert t.tuple == (r, c)
    
    tc = t.copy()
    assert t == tc
    tc += 1
    assert t != tc
    del tc
    
