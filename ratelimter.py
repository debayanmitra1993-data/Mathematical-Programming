from collections import deque
import time

class RateLimiter:
  def __init__(self, capacity):
    self.capacity = capacity
    self.q = deque()
    self.cnt = 0
  
  def is_req_allowed(self) -> bool:
    now = time.time()
    if len(self.q) == 0:
      self.q.append(now)
      self.cnt += 1
      return True
    
    while len(self.q) > 0:
      if now - self.q[0] > 1:
        self.q.popleft()
        self.cnt -= 1
      else:
        break
    
    if self.cnt < self.capacity:
      self.q.append(now)
      self.cnt += 1
      return True
    else:
      return False
